import re


def clean_text(text):
    text = text or ""
    text = re.sub(r"\s+", " ", text).strip()
    return text


def word_count(text):
    return len(re.findall(r"\b\w+\b", text))


def sentence_count(text):
    sentences = re.split(r"[.!?]+", text)
    return len([s for s in sentences if s.strip()])


def extract_hashtags(text):
    return re.findall(r"#\w+", text)


def extract_mentions(text):
    return re.findall(r"@\w+", text)


def detect_cta(text):
    cta_patterns = [
        "comment",
        "share",
        "follow",
        "like",
        "subscribe",
        "learn more",
        "visit",
        "click",
        "download",
        "sign up",
        "try now",
        "get started",
        "buy now",
        "save this"
    ]

    text_lower = text.lower()

    return [
        phrase
        for phrase in cta_patterns
        if phrase in text_lower
    ]


def detect_hook(text):
    first_sentence = re.split(r"[.!?]+", text.strip())[0].strip()

    if not first_sentence:
        return {
            "strength": 0,
            "text": ""
        }

    hook_words = [
        "why",
        "how",
        "what if",
        "discover",
        "secret",
        "mistake",
        "stop",
        "learn",
        "imagine",
        "today",
        "the biggest",
        "the best",
        "here's",
        "this is"
    ]

    lower_hook = first_sentence.lower()

    strength = 40

    for word in hook_words:
        if word in lower_hook:
            strength += 10

    if "?" in first_sentence:
        strength += 10

    if len(first_sentence.split()) <= 15:
        strength += 5

    if len(first_sentence.split()) >= 4:
        strength += 5

    return {
        "strength": min(strength, 100),
        "text": first_sentence
    }


def sentiment_score(text):
    positive_words = {
        "amazing", "awesome", "best", "great", "love",
        "success", "exciting", "happy", "powerful",
        "win", "growth", "effective", "improve",
        "excellent", "helpful", "valuable"
    }

    negative_words = {
        "bad", "worst", "hate", "fail", "failure",
        "problem", "poor", "difficult", "risk",
        "loss", "weak", "error", "boring", "useless"
    }

    words = re.findall(
        r"\b[a-zA-Z]+\b",
        text.lower()
    )

    positive = sum(
        1 for word in words
        if word in positive_words
    )

    negative = sum(
        1 for word in words
        if word in negative_words
    )

    total = positive + negative

    if total == 0:
        return {
            "label": "Neutral",
            "score": 50
        }

    score = 50 + ((positive - negative) / total) * 50

    if score >= 65:
        label = "Positive"
    elif score <= 35:
        label = "Negative"
    else:
        label = "Neutral"

    return {
        "label": label,
        "score": round(score)
    }


def readability_score(text):
    words = max(word_count(text), 1)
    sentences = max(sentence_count(text), 1)

    average_sentence_length = words / sentences

    score = 100

    if average_sentence_length > 25:
        score -= 20
    elif average_sentence_length > 18:
        score -= 10

    if words > 300:
        score -= 15

    if words < 20:
        score -= 10

    return max(0, min(100, score))


def hashtag_score(text):
    hashtags = extract_hashtags(text)

    if len(hashtags) == 0:
        return 40

    if 2 <= len(hashtags) <= 8:
        return 100

    if len(hashtags) <= 12:
        return 75

    return 50


def platform_score(platform, text):
    hook = detect_hook(text)["strength"]
    sentiment = sentiment_score(text)["score"]
    readability = readability_score(text)

    hashtags = extract_hashtags(text)
    cta = detect_cta(text)

    hashtag_component = hashtag_score(text)
    cta_component = min(len(cta) * 20, 100)

    platform = (platform or "General").lower()

    if platform == "instagram":

        score = (
            hook * 0.35 +
            hashtag_component * 0.25 +
            cta_component * 0.20 +
            sentiment * 0.10 +
            readability * 0.10
        )

    elif platform == "linkedin":

        score = (
            hook * 0.20 +
            readability * 0.25 +
            sentiment * 0.20 +
            cta_component * 0.20 +
            hashtag_component * 0.15
        )

        if word_count(text) >= 40:
            score += 5

    elif platform == "x / twitter":

        score = (
            hook * 0.40 +
            readability * 0.25 +
            cta_component * 0.15 +
            sentiment * 0.10 +
            hashtag_component * 0.10
        )

        if word_count(text) <= 50:
            score += 5
        else:
            score -= 10

    elif platform == "facebook":

        score = (
            cta_component * 0.30 +
            sentiment * 0.20 +
            hook * 0.20 +
            readability * 0.15 +
            hashtag_component * 0.15
        )

    else:

        score = (
            hook * 0.35 +
            sentiment * 0.20 +
            cta_component * 0.20 +
            hashtag_component * 0.15 +
            readability * 0.10
        )

    return max(0, min(100, round(score)))


def generate_suggestions(text):
    suggestions = []

    hook = detect_hook(text)
    cta = detect_cta(text)
    hashtags = extract_hashtags(text)
    readability = readability_score(text)

    if hook["strength"] < 60:
        suggestions.append(
            "Strengthen the opening hook with a question, bold statement, or curiosity-driven first line."
        )

    if not cta:
        suggestions.append(
            "Add a clear call-to-action such as asking readers to comment, share, follow, or learn more."
        )

    if not hashtags:
        suggestions.append(
            "Add a small number of relevant hashtags to improve discoverability."
        )
    elif len(hashtags) > 12:
        suggestions.append(
            "Reduce the number of hashtags and keep only the most relevant ones."
        )

    if readability < 60:
        suggestions.append(
            "Shorten long sentences and break the content into smaller, easier-to-read sections."
        )

    if word_count(text) < 30:
        suggestions.append(
            "Add more useful context or value so the post provides stronger information."
        )

    if not suggestions:
        suggestions.append(
            "The content is already balanced. Test variations of the hook and CTA to improve engagement further."
        )

    return suggestions


def platform_suggestions(platform, text):
    platform = (platform or "General").lower()

    suggestions = []

    hashtags = extract_hashtags(text)
    cta = detect_cta(text)

    if platform == "instagram":

        if len(hashtags) < 3:
            suggestions.append(
                "For Instagram, consider adding a few highly relevant hashtags."
            )

        if not cta:
            suggestions.append(
                "For Instagram, add a clear engagement CTA such as comment, save, or share."
            )

    elif platform == "linkedin":

        if word_count(text) < 40:
            suggestions.append(
                "For LinkedIn, add more professional context, insight, or a practical takeaway."
            )

        if not cta:
            suggestions.append(
                "For LinkedIn, finish with a discussion-oriented question or CTA."
            )

    elif platform == "x / twitter":

        if word_count(text) > 50:
            suggestions.append(
                "For X, tighten the copy and make the key message more immediate."
            )

    elif platform == "facebook":

        if not cta:
            suggestions.append(
                "For Facebook, add a conversational CTA that encourages comments or shares."
            )

    return suggestions


def analyze_text(text, platform="General"):
    text = clean_text(text)

    sentiment = sentiment_score(text)
    hook = detect_hook(text)
    hashtags = extract_hashtags(text)
    mentions = extract_mentions(text)
    cta = detect_cta(text)
    readability = readability_score(text)

    score = platform_score(
        platform,
        text
    )

    suggestions = generate_suggestions(text)

    suggestions.extend(
        platform_suggestions(
            platform,
            text
        )
    )

    return {
        "word_count": word_count(text),
        "sentence_count": sentence_count(text),
        "sentiment": sentiment,
        "hook": hook,
        "hashtags": hashtags,
        "mentions": mentions,
        "cta": cta,
        "readability": readability,
        "engagement_score": score,
        "suggestions": suggestions
    }