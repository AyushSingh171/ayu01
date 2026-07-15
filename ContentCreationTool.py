import os
import json
import re
from datetime import datetime
from string import Template

class ContentCreationTool:
    """A comprehensive content creation tool for various content types."""

    def __init__(self):
        self.content_library = []
        self.templates = self._load_default_templates()
        self.word_count_goals = {}

    def _load_default_templates(self):
        """Load default content templates."""
        return {
            "blog_post": {
                "structure": [
                    "Title",
                    "Introduction",
                    "Main Points (3-5)",
                    "Conclusion",
                    "Call to Action"
                ],
                "template": """# $title

## Introduction
$introduction

## Key Points

### $point1_title
$point1_content

### $point2_title
$point2_content

### $point3_title
$point3_content

## Conclusion
$conclusion

## What's Next?
$call_to_action
"""
            },
            "social_media": {
                "structure": [
                    "Hook",
                    "Body",
                    "Call to Action",
                    "Hashtags"
                ],
                "template": """$hook

$body

$call_to_action

$hashtags
"""
            },
            "email_newsletter": {
                "structure": [
                    "Subject Line",
                    "Preview Text",
                    "Greeting",
                    "Body",
                    "CTA Button",
                    "Footer"
                ],
                "template": """Subject: $subject_line
Preview: $preview_text

$greeting,

$body

[$cta_button_text]

$footer
"""
            },
            "product_description": {
                "structure": [
                    "Product Name",
                    "Tagline",
                    "Features",
                    "Benefits",
                    "Specifications",
                    "Price/CTA"
                ],
                "template": """# $product_name
*$tagline*

## Features
$features

## Benefits
$benefits

## Specifications
$specifications

**$price**
$cta
"""
            },
            "press_release": {
                "structure": [
                    "Headline",
                    "Subheadline",
                    "Dateline",
                    "Lead Paragraph",
                    "Body",
                    "Boilerplate",
                    "Contact Info"
                ],
                "template": """FOR IMMEDIATE RELEASE

# $headline
## $subheadline

**$dateline** — $lead_paragraph

$body

### About $company_name
$boilerplate

### Media Contact
$contact_info
"""
            }
        }

    # -------------------------
    # Content Generation
    # -------------------------

    def generate_outline(self, content_type, topic, num_points=3):
        """Generate a content outline based on type and topic."""
        if content_type not in self.templates:
            available = ", ".join(self.templates.keys())
            return f"Unknown content type. Available types: {available}"

        outline = {
            "content_type": content_type,
            "topic": topic,
            "created_at": datetime.now().isoformat(),
            "structure": self.templates[content_type]["structure"],
            "sections": []
        }

        for section in self.templates[content_type]["structure"]:
            outline["sections"].append({
                "name": section,
                "content": f"[Write {section.lower()} about '{topic}' here]",
                "status": "pending"
            })

        return outline

    def create_from_template(self, content_type, **kwargs):
        """Create content from a template with provided variables."""
        if content_type not in self.templates:
            available = ", ".join(self.templates.keys())
            return f"Unknown content type. Available types: {available}"

        template = Template(self.templates[content_type]["template"])
        try:
            content = template.safe_substitute(**kwargs)
            content_entry = {
                "id": len(self.content_library) + 1,
                "type": content_type,
                "content": content,
                "created_at": datetime.now().isoformat(),
                "status": "draft",
                "metadata": kwargs
            }
            self.content_library.append(content_entry)
            return content_entry
        except Exception as e:
            return f"Error creating content: {str(e)}"

    # -------------------------
    # Content Editing & Analysis
    # -------------------------

    def analyze_content(self, text):
        """Analyze content for readability and statistics."""
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        sentences = [s for s in sentences if s.strip()]
        paragraphs = text.split('\n\n')
        paragraphs = [p for p in paragraphs if p.strip()]

        # Word frequency
        word_freq = {}
        for word in words:
            clean_word = re.sub(r'[^\w]', '', word.lower())
            if clean_word and len(clean_word) > 3:
                word_freq[clean_word] = word_freq.get(clean_word, 0) + 1

        # Average word length
        avg_word_length = sum(len(w) for w in words) / len(words) if words else 0

        # Average sentence length
        avg_sentence_length = len(words) / len(sentences) if sentences else 0

        # Readability score (simplified Flesch-Kincaid approximation)
        syllable_count = sum(self._count_syllables(w) for w in words)
        if words and sentences:
            readability = (
                206.835
                - 1.015 * (len(words) / len(sentences))
                - 84.6 * (syllable_count / len(words))
            )
        else:
            readability = 0

        # Top keywords
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        top_keywords = sorted_words[:10]

        return {
            "word_count": len(words),
            "sentence_count": len(sentences),
            "paragraph_count": len(paragraphs),
            "avg_word_length": round(avg_word_length, 2),
            "avg_sentence_length": round(avg_sentence_length, 2),
            "readability_score": round(readability, 2),
            "readability_level": self._get_readability_level(readability),
            "top_keywords": top_keywords,
            "estimated_read_time": f"{max(1, len(words) // 200)} min"
        }

    def _count_syllables(self, word):
        """Estimate syllable count for a word."""
        word = word.lower()
        count = 0
        vowels = "aeiouy"
        if word[0] in vowels:
            count += 1
        for i in range(1, len(word)):
            if word[i] in vowels and word[i - 1] not in vowels:
                count += 1
        if word.endswith("e"):
            count -= 1
        if count == 0:
            count = 1
        return count

    def _get_readability_level(self, score):
        """Convert readability score to a level."""
        if score >= 90:
            return "Very Easy (5th grade)"
        elif score >= 80:
            return "Easy (6th grade)"
        elif score >= 70:
            return "Fairly Easy (7th grade)"
        elif score >= 60:
            return "Standard (8th-9th grade)"
        elif score >= 50:
            return "Fairly Difficult (10th-12th grade)"
        elif score >= 30:
            return "Difficult (College)"
        else:
            return "Very Difficult (Professional)"

    def improve_content(self, text):
        """Suggest improvements for content."""
        suggestions = []
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        sentences = [s for s in sentences if s.strip()]

        # Check for passive voice indicators
        passive_indicators = ["was", "were", "been", "being", "is", "are", "am"]
        passive_count = 0
        for i, word in enumerate(words):
            if word.lower() in passive_indicators and i + 1 < len(words):
                if words[i + 1].endswith("ed") or words[i + 1].endswith("en"):
                    passive_count += 1

        if passive_count > 2:
            suggestions.append({
                "type": "style",
                "issue": "Excessive passive voice",
                "suggestion": f"Found {passive_count} potential passive voice instances. Consider using active voice.",
                "priority": "medium"
            })

        # Check sentence length
        long_sentences = [s for s in sentences if len(s.split()) > 25]
        if long_sentences:
            suggestions.append({
                "type": "readability",
                "issue": "Long sentences",
                "suggestion": f"Found {len(long_sentences)} sentences over 25 words. Consider breaking them up.",
                "priority": "medium"
            })

        # Check for repeated words
        word_freq = {}
        for word in words:
            clean = re.sub(r'[^\w]', '', word.lower())
            if len(clean) > 4:
                word_freq[clean] = word_freq.get(clean, 0) + 1

        overused = [(w, c) for w, c in word_freq.items() if c > 3]
        if overused:
            suggestions.append({
                "type": "vocabulary",
                "issue": "Repeated words",
                "suggestion": f"Words used more than 3 times: {', '.join(w for w, c in overused)}. Consider synonyms.",
                "priority": "low"
            })

        # Check for weak words
        weak_words = ["very", "really", "just", "quite", "somewhat", "things", "stuff"]
        found_weak = [w for w in words if w.lower() in weak_words]
        if found_weak:
            suggestions.append({
                "type": "style",
                "issue": "Weak/filler words",
                "suggestion": f"Found weak words: {', '.join(set(found_weak))}. Replace with stronger alternatives.",
                "priority": "low"
            })

        # Check for missing structure
        if len(text) > 500 and '\n' not in text:
            suggestions.append({
                "type": "structure",
                "issue": "No paragraph breaks",
                "suggestion": "Long content without paragraph breaks. Add breaks for better readability.",
                "priority": "high"
            })

        # Check word count
        if len(words) < 300:
            suggestions.append({
                "type": "length",
                "issue": "Short content",
                "suggestion": "Content under 300 words may not rank well for SEO. Consider expanding.",
                "priority": "medium"
            })

        return {
            "total_suggestions": len(suggestions),
            "suggestions": suggestions,
            "overall_score": max(0, 100 - (len(suggestions) * 15))
        }

    # -------------------------
    # SEO Tools
    # -------------------------

    def seo_analysis(self, text, target_keyword=""):
        """Perform basic SEO analysis on content."""
        words = text.lower().split()
        word_count = len(words)

        analysis = {
            "word_count": word_count,
            "meets_minimum_length": word_count >= 300,
            "has_headings": bool(re.search(r'^#+\s', text, re.MULTILINE)),
            "has_links": bool(re.search(r'\[.*?\]\(.*?\)', text)),
            "has_images": bool(re.search(r'!\[.*?\]\(.*?\)', text)),
        }

        if target_keyword:
            keyword_lower = target_keyword.lower()
            keyword_count = text.lower().count(keyword_lower)
            keyword_density = (keyword_count / word_count * 100) if word_count > 0 else 0

            analysis["keyword_analysis"] = {
                "keyword": target_keyword,
                "occurrences": keyword_count,
                "density": f"{keyword_density:.2f}%",
                "density_optimal": 1.0 <= keyword_density <= 3.0,
                "in_first_100_words": keyword_lower in " ".join(words[:100]),
                "recommendation": self._get_keyword_recommendation(keyword_density)
            }

        # Meta description check
        first_sentence = re.split(r'[.!?]', text)[0] if text else ""
        analysis["meta_suggestion"] = {
            "length": len(first_sentence),
            "optimal": 120 <= len(first_sentence) <= 160,
            "text": first_sentence[:160]
        }

        return analysis

    def _get_keyword_recommendation(self, density):
        """Get keyword density recommendation."""
        if density < 0.5:
            return "Keyword density too low. Add more natural mentions of the keyword."
        elif density < 1.0:
            return "Keyword density is slightly low. Consider a few more mentions."
        elif density <= 3.0:
            return "Keyword density is optimal!"
        else:
            return "Keyword density too high. Risk of keyword stuffing. Reduce mentions."

    def generate_meta_tags(self, title, description, keywords):
        """Generate HTML meta tags for content."""
        meta_tags = f"""<!-- SEO Meta Tags -->
<title>{title[:60]}</title>
<meta name="description" content="{description[:160]}">
<meta name="keywords" content="{', '.join(keywords[:10])}">

<!-- Open Graph Tags -->
<meta property="og:title" content="{title[:60]}">
<meta property="og:description" content="{description[:160]}">
<meta property="og:type" content="article">

<!-- Twitter Card Tags -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title[:60]}">
<meta name="twitter:description" content="{description[:160]}">
"""
        return meta_tags

    # -------------------------
    # Content Calendar
    # -------------------------

    def create_content_calendar(self, topics, start_date=None, frequency="weekly"):
        """Create a content calendar."""
        if start_date is None:
            start_date = datetime.now()
        elif isinstance(start_date, str):
            start_date = datetime.strptime(start_date, "%Y-%m-%d")

        frequency_days = {
            "daily": 1,
            "weekly": 7,
            "biweekly": 14,
            "monthly": 30
        }

        days_between = frequency_days.get(frequency, 7)
        calendar = []

        for i, topic in enumerate(topics):
            from datetime import timedelta
            publish_date = start_date + timedelta(days=i * days_between)
            calendar.append({
                "id": i + 1,
                "topic": topic,
                "scheduled_date": publish_date.strftime("%Y-%m-%d"),
                "day_of_week": publish_date.strftime("%A"),
                "status": "planned",
                "content_type": "blog_post",
                "assigned_to": "",
                "notes": ""
            })

        return {
            "calendar_name": "Content Calendar",
            "frequency": frequency,
            "total_pieces": len(topics),
            "start_date": start_date.strftime("%Y-%m-%d"),
            "entries": calendar
        }

    # -------------------------
    # Headline Generator
    # -------------------------

    def generate_headlines(self, topic, style="mixed"):
        """Generate headline ideas for a topic."""
        templates = {
            "how_to": [
                f"How to {topic} in {n} Simple Steps" for n in [5, 7, 10]
            ] + [
                f"How to {topic} Like a Pro",
                f"The Beginner's Guide to {topic}",
                f"How to {topic} (Even If You've Never Done It Before)"
            ],
            "listicle": [
                f"{n} {topic} Tips That Actually Work" for n in [5, 7, 10, 15]
            ] + [
                f"The Top {n} {topic} Strategies for {datetime.now().year}" for n in [5, 10]
            ] + [
                f"{n} {topic} Mistakes You're Probably Making" for n in [5, 7]
            ],
            "question": [
                f"What Is {topic} and Why Should You Care?",
                f"Is {topic} Worth It? Here's What We Found",
                f"Why Is {topic} So Important in {datetime.now().year}?",
                f"What Everyone Gets Wrong About {topic}",
                f"Can {topic} Really Change Your Life?"
            ],
            "power": [
                f"The Ultimate Guide to {topic}",
                f"Everything You Need to Know About {topic}",
                f"The Secret to {topic} Nobody Talks About",
                f"{topic}: The Complete Guide ({datetime.now().year} Edition)",
                f"Master {topic} with These Proven Strategies"
            ],
            "emotional": [
                f"Why {topic} Changed Everything for Me",
                f"The Truth About {topic} That Will Surprise You",
                f"I Tried {topic} for 30 Days — Here's What Happened",
                f"Stop Struggling with {topic}: A Better Way",
                f"The {topic} Hack That Saved Me Hours Every Week"
            ]
        }

        if style == "mixed":
            headlines = []
            for style_headlines in templates.values():
                headlines.extend(style_headlines[:2])
            return headlines
        elif style in templates:
            return templates[style]
        else:
            return templates["power"]

    # -------------------------
    # Content Library Management
    # -------------------------

    def save_content(self, content, title, content_type, tags=None):
        """Save content to the library."""
        entry = {
            "id": len(self.content_library) + 1,
            "title": title,
            "type": content_type,
            "content": content,
            "tags": tags or [],
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "status": "draft",
            "version": 1
        }
        self.content_library.append(entry)
        return entry

    def search_content(self, query):
        """Search content library."""
        results = []
        for item in self.content_library:
            if (query.lower() in item.get("title", "").lower() or
                query.lower() in item.get("content", "").lower() or
                query.lower() in " ".join(item.get("tags", [])).lower()):
                results.append(item)
        return results

    def get_content_stats(self):
        """Get statistics about the content library."""
        if not self.content_library:
            return {"total_pieces": 0, "message": "No content in library yet."}

        type_counts = {}
        status_counts = {}
        total_words = 0

        for item in self.content_library:
            content_type = item.get("type", "unknown")
            status = item.get("status", "unknown")
            type_counts[content_type] = type_counts.get(content_type, 0) + 1
            status_counts[status] = status_counts.get(status, 0) + 1
            total_words += len(item.get("content", "").split())

        return {
            "total_pieces": len(self.content_library),
            "by_type": type_counts,
            "by_status": status_counts,
            "total_words": total_words,
            "avg_words_per_piece": total_words // len(self.content_library)
        }

    # -------------------------
    # Export Functions
    # -------------------------

    def export_content(self, content_id, format="markdown"):
        """Export content in various formats."""
        content_item = None
        for item in self.content_library:
            if item["id"] == content_id:
                content_item = item
                break

        if not content_item:
            return "Content not found."

        if format == "markdown":
            return content_item["content"]
        elif format == "html":
            return self._markdown_to_html(content_item["content"])
        elif format == "json":
            return json.dumps(content_item, indent=2)
        elif format == "text":
            # Strip markdown formatting
            text = re.sub(r'[#*_\[\]\(\)]', '', content_item["content"])
            return text
        else:
            return f"Unsupported format: {format}"

    def _markdown_to_html(self, markdown_text):
        """Simple markdown to HTML conversion."""
        html = markdown_text

        # Headers
        html = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
        html = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
        html = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)

        # Bold and italic
        html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
        html = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html)

        # Paragraphs
        paragraphs = html.split('\n\n')
        processed = []
        for p in paragraphs:
            if not p.strip().startswith('<h'):
                processed.append(f'<p>{p.strip()}</p>')
            else:
                processed.append(p)

        return '\n'.join(processed)


# -------------------------
# Demo / CLI Interface
# -------------------------

def main():
    """Demo the content creation tool."""
    tool = ContentCreationTool()

    print("=" * 60)
    print("       CONTENT CREATION TOOL")
    print("=" * 60)

    while True:
        print("\n📝 MENU:")
        print("-" * 40)
        print("1.  Generate Content Outline")
        print("2.  Create from Template")
        print("3.  Analyze Content")
        print("4.  Get Improvement Suggestions")
        print("5.  SEO Analysis")
        print("6.  Generate Headlines")
        print("7.  Create Content Calendar")
        print("8.  Generate Meta Tags")
        print("9.  View Content Library Stats")
        print("10. List Available Templates")
        print("0.  Exit")
        print("-" * 40)

        choice = input("\nSelect option: ").strip()

        if choice == "0":
            print("\n👋 Thanks for using the Content Creation Tool!")
            break

        elif choice == "1":
            print("\nAvailable types: blog_post, social_media, email_newsletter, product_description, press_release")
            content_type = input("Content type: ").strip()
            topic = input("Topic: ").strip()
            outline = tool.generate_outline(content_type, topic)
            print("\n📋 OUTLINE:")
            print(json.dumps(outline, indent=2))

        elif choice == "2":
            print("\nAvailable types: blog_post, social_media, email_newsletter, product_description, press_release")
            content_type = input("Content type: ").strip()

            if content_type == "social_media":
                hook = input("Hook (attention grabber): ").strip()
                body = input("Body: ").strip()
                cta = input("Call to action: ").strip()
                hashtags = input("Hashtags: ").strip()
                result = tool.create_from_template(
                    content_type,
                    hook=hook, body=body,
                    call_to_action=cta, hashtags=hashtags
                )
            elif content_type == "blog_post":
                title = input("Title: ").strip()
                intro = input("Introduction: ").strip()
                p1_title = input("Point 1 title: ").strip()
                p1_content = input("Point 1 content: ").strip()
                p2_title = input("Point 2 title: ").strip()
                p2_content = input("Point 2 content: ").strip()
                p3_title = input("Point 3 title: ").strip()
                p3_content = input("Point 3 content: ").strip()
                conclusion = input("Conclusion: ").strip()
                cta = input("Call to action: ").strip()
                result = tool.create_from_template(
                    content_type,
                    title=title, introduction=intro,
                    point1_title=p1_title, point1_content=p1_content,
                    point2_title=p2_title, point2_content=p2_content,
                    point3_title=p3_title, point3_content=p3_content,
                    conclusion=conclusion, call_to_action=cta
                )
            else:
                print("Interactive input for this type not implemented in demo. Using outline instead.")
                topic = input("Topic: ").strip()
                result = tool.generate_outline(content_type, topic)

            print("\n✅ CONTENT CREATED:")
            if isinstance(result, dict) and "content" in result:
                print(result["content"])
            else:
                print(json.dumps(result, indent=2))

        elif choice == "3":
            print("\nPaste your content (type 'END' on a new line when done):")
            lines = []
            while True:
                line = input()
                if line.strip() == "END":
                    break
                lines.append(line)
            text = "\n".join(lines)
            analysis = tool.analyze_content(text)
            print("\n📊 CONTENT ANALYSIS:")
            for key, value in analysis.items():
                print(f"  {key}: {value}")

        elif choice == "4":
            print("\nPaste your content (type 'END' on a new line when done):")
            lines = []
            while True:
                line = input()
                if line.strip() == "END":
                    break
                lines.append(line)
            text = "\n".join(lines)
            suggestions = tool.improve_content(text)
            print(f"\n💡 SUGGESTIONS (Score: {suggestions['overall_score']}/100):")
            for s in suggestions["suggestions"]:
                print(f"  [{s['priority'].upper()}] {s['issue']}: {s['suggestion']}")

        elif choice == "5":
            print("\nPaste your content (type 'END' on a new line when done):")
            lines = []
            while True:
                line = input()
                if line.strip() == "END":
                    break
                lines.append(line)
            text = "\n".join(lines)
            keyword = input("Target keyword (optional): ").strip()
            seo = tool.seo_analysis(text, keyword)
            print("\n🔍 SEO ANALYSIS:")
            print(json.dumps(seo, indent=2))

        elif choice == "6":
            topic = input("Topic: ").strip()
            print("Style (how_to, listicle, question, power, emotional, mixed): ")
            style = input().strip() or "mixed"
            headlines = tool.generate_headlines(topic, style)
            print(f"\n📰 HEADLINE IDEAS for '{topic}':")
            for i, h in enumerate(headlines, 1):
                print(f"  {i}. {h}")

        elif choice == "7":
            print("Enter topics (comma-separated): ")
            topics = [t.strip() for t in input().split(",")]
            frequency = input("Frequency (daily/weekly/biweekly/monthly): ").strip() or "weekly"
            calendar = tool.create_content_calendar(topics, frequency=frequency)
            print("\n📅 CONTENT CALENDAR:")
            for entry in calendar["entries"]:
                print(f"  {entry['scheduled_date']} ({entry['day_of_week']}): {entry['topic']}")

        elif choice == "8":
            title = input("Page title: ").strip()
            description = input("Meta description: ").strip()
            keywords = [k.strip() for k in input("Keywords (comma-separated): ").split(",")]
            meta = tool.generate_meta_tags(title, description, keywords)
            print("\n🏷️ META TAGS:")
            print(meta)

        elif choice == "9":
            stats = tool.get_content_stats()
            print("\n📈 LIBRARY STATS:")
            print(json.dumps(stats, indent=2))

        elif choice == "10":
            print("\n📑 AVAILABLE TEMPLATES:")
            for name, template in tool.templates.items():
                print(f"\n  {name}:")
                print(f"    Structure: {', '.join(template['structure'])}")

        else:
            print("❌ Invalid option. Please try again.")


if __name__ == "__main__":
    main()