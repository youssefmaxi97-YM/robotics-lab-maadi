from django.db import models
from modelcluster.fields import ParentalKey
from rest_framework.fields import Field
from wagtail import blocks
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from wagtail.api import APIField
from wagtail.fields import RichTextField, StreamField
from wagtail.models import Orderable, Page
from wagtail.snippets.models import register_snippet


# =============================================================================
# Custom API Serializers
# =============================================================================
class ImageSerializedField(Field):
    """
    Serializes a Wagtail Image into a clean JSON object with direct URL,
    dimensions, and title so the Astro SSR frontend never sees raw integer IDs.
    """

    def to_representation(self, value):
        if not value:
            return None
        try:
            return {
                "id": value.id,
                "title": value.title,
                "url": value.file.url,
                "width": value.width,
                "height": value.height,
                "alt": value.title,
            }
        except Exception:
            return None


# =============================================================================
# Reusable StreamField Blocks
# =============================================================================
class CapabilityBlock(blocks.StructBlock):
    title = blocks.CharBlock(required=True, max_length=120)
    spec_tag = blocks.CharBlock(required=False, max_length=80)
    description = blocks.TextBlock(required=True)
    icon = blocks.CharBlock(required=False, default="cpu", max_length=50)

    class Meta:
        icon = "cog"
        label = "Capability / Technical Pillar"


class SyllabusModuleBlock(blocks.StructBlock):
    week_number = blocks.IntegerBlock(required=True, min_value=1)
    week_label = blocks.CharBlock(required=True, max_length=50, default="Week 1")
    title = blocks.CharBlock(required=True, max_length=160)
    lesson_summary = blocks.TextBlock(required=True)
    hands_on_build = blocks.CharBlock(required=True, max_length=200)
    key_concepts = blocks.CharBlock(required=False, max_length=255)

    class Meta:
        icon = "list-ol"
        label = "Syllabus Week Module"


class HardwareSpecBlock(blocks.StructBlock):
    label = blocks.CharBlock(required=True, max_length=100)
    value = blocks.CharBlock(required=True, max_length=255)

    class Meta:
        icon = "placeholder"
        label = "Hardware Specification"


class AgeTrackSummaryBlock(blocks.StructBlock):
    age_range = blocks.CharBlock(required=True, max_length=40)
    track_name = blocks.CharBlock(required=True, max_length=100)
    tagline = blocks.CharBlock(required=True, max_length=180)
    hardware_platforms = blocks.CharBlock(required=True, max_length=180)
    description = blocks.TextBlock(required=True)

    class Meta:
        icon = "group"
        label = "Age Track Overview"


class EquipmentMachineBlock(blocks.StructBlock):
    name = blocks.CharBlock(required=True, max_length=120)
    category = blocks.CharBlock(required=True, max_length=80)
    specs = blocks.CharBlock(required=True, max_length=220)
    use_case = blocks.TextBlock(required=True)

    class Meta:
        icon = "cogs"
        label = "Lab Fabrication Machine"


# =============================================================================
# 1. Testimonial Snippet Model (is_approved=True exposed to API)
# =============================================================================
@register_snippet
class Testimonial(models.Model):
    CATEGORY_CHOICES = [
        ("stem_kids", "Kids & Teens STEM Track"),
        ("prototyping", "Hardware Prototyping & R&D"),
        ("competition", "Robotics Competition Team"),
    ]

    author_name = models.CharField(max_length=120)
    role = models.CharField(
        max_length=150,
        help_text="e.g., Parent of 11yo Student (Maadi) or Founder at CairoAgriTech",
    )
    category = models.CharField(
        max_length=30, choices=CATEGORY_CHOICES, default="stem_kids"
    )
    quote = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)
    project_or_course = models.CharField(
        max_length=160,
        blank=True,
        help_text="Course completed or hardware prototype delivered",
    )
    avatar = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    avatar_url = models.URLField(
        blank=True,
        help_text="Optional external avatar URL if not using Wagtail image library",
    )
    is_approved = models.BooleanField(
        default=True,
        help_text="Only testimonials with is_approved=True are exposed to the public API",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    panels = [
        MultiFieldPanel(
            [
                FieldPanel("author_name"),
                FieldPanel("role"),
                FieldPanel("category"),
                FieldPanel("project_or_course"),
                FieldPanel("rating"),
                FieldPanel("is_approved"),
            ],
            heading="Reviewer Details",
        ),
        FieldPanel("quote"),
        MultiFieldPanel(
            [
                FieldPanel("avatar"),
                FieldPanel("avatar_url"),
            ],
            heading="Reviewer Avatar",
        ),
    ]

    api_fields = [
        APIField("author_name"),
        APIField("role"),
        APIField("category"),
        APIField("quote"),
        APIField("rating"),
        APIField("project_or_course"),
        APIField("avatar", serializer=ImageSerializedField()),
        APIField("avatar_url"),
        APIField("avatar_data"),
        APIField("is_approved"),
        APIField("created_at"),
    ]

    @property
    def avatar_data(self):
        if self.avatar:
            return ImageSerializedField().to_representation(self.avatar)
        if self.avatar_url:
            return {"url": self.avatar_url, "alt": self.author_name}
        return None

    def to_api_dict(self):
        return {
            "id": self.id,
            "author_name": self.author_name,
            "role": self.role,
            "category": self.category,
            "category_display": self.get_category_display(),
            "quote": self.quote,
            "rating": self.rating,
            "project_or_course": self.project_or_course,
            "avatar": self.avatar_data,
            "is_approved": self.is_approved,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def __str__(self):
        status = "Approved" if self.is_approved else "Pending"
        return f"{self.author_name} ({self.role}) [{status}]"

    class Meta:
        ordering = ["-created_at", "id"]
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"


# =============================================================================
# 2. HomePage & Orderables
# =============================================================================
class HomePageStat(Orderable):
    page = ParentalKey("home.HomePage", on_delete=models.CASCADE, related_name="key_stats")
    stat_value = models.CharField(max_length=40, help_text="e.g., 1,200+")
    stat_label = models.CharField(max_length=100, help_text="e.g., Young Engineers Trained")
    stat_detail = models.CharField(
        max_length=160, blank=True, help_text="e.g., Ages 6–18 in Maadi & Greater Cairo"
    )

    panels = [
        FieldPanel("stat_value"),
        FieldPanel("stat_label"),
        FieldPanel("stat_detail"),
    ]

    api_fields = [
        APIField("stat_value"),
        APIField("stat_label"),
        APIField("stat_detail"),
    ]


class HomePageFeaturedCourse(Orderable):
    page = ParentalKey(
        "home.HomePage", on_delete=models.CASCADE, related_name="featured_course_links"
    )
    course = models.ForeignKey(
        "home.CoursePage",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    highlight_badge = models.CharField(
        max_length=60, blank=True, default="Popular Track"
    )

    panels = [
        FieldPanel("course"),
        FieldPanel("highlight_badge"),
    ]

    @property
    def course_summary(self):
        if not self.course:
            return None
        return self.course.to_card_dict()

    api_fields = [
        APIField("highlight_badge"),
        APIField("course_summary"),
    ]


class HomePage(Page):
    max_count = 1

    # Hero Banner
    hero_badge = models.CharField(
        max_length=120,
        default="MAADI'S PREMIER ROBOTICS EDUCATION & HARDWARE R&D LAB",
    )
    hero_title = models.CharField(
        max_length=220,
        default="Engineering the Future: Youth STEM Academy & Rapid Hardware Lab",
    )
    hero_subtitle = models.TextField(
        default=(
            "Based in the heart of Maadi, Cairo, Robotics Lab empowers kids and teens (Ages 6–18) "
            "to build real robots, code embedded systems, and win international competitions—while "
            "delivering industrial-grade PCB design, 3D printing, and custom hardware prototyping."
        )
    )
    hero_primary_cta_text = models.CharField(
        max_length=80, default="Explore Kids & Teens Tracks"
    )
    hero_primary_cta_url = models.CharField(max_length=200, default="/courses")
    hero_secondary_cta_text = models.CharField(
        max_length=80, default="Custom Hardware Prototyping"
    )
    hero_secondary_cta_url = models.CharField(max_length=200, default="/prototyping")
    hero_image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    hero_image_url = models.CharField(
        max_length=500,
        blank=True,
        default="/images/gallery/hero-fun-robotics.jpg",
    )

    # Dual-Pillar Mission Summary (STEM Education + Hardware R&D)
    mission_heading = models.CharField(
        max_length=180,
        default="Two Core Pillars Under One High-Tech Roof in Maadi",
    )
    mission_summary = RichTextField(
        blank=True,
        default=(
            "<p>At Robotics Lab Maadi, students learn inside a real working hardware laboratory. "
            "Instead of simulated toys, our young engineers work alongside embedded systems designers, "
            "CNC & 3D printing specialists, and competition mentors.</p>"
        ),
    )
    stem_pillar_title = models.CharField(
        max_length=140,
        default="Pillar 01 — Kids & Teens Robotics, Coding & STEM Engineering",
    )
    stem_pillar_description = models.TextField(
        default=(
            "Structured, progressive hands-on engineering tracks for Ages 6–9, 10–13, and 14–18. "
            "From LEGO Spike Prime and Arduino C++ to Raspberry Pi AI vision and custom PCB design."
        )
    )
    hardware_pillar_title = models.CharField(
        max_length=140,
        default="Pillar 02 — Custom Hardware Development & Rapid Prototyping",
    )
    hardware_pillar_description = models.TextField(
        default=(
            "End-to-end hardware engineering for startups, researchers, and industrial teams: "
            "multi-layer PCB layout, STM32/ESP32 firmware, CAD enclosures, SLA/FDM 3D printing, and functional DFM prototypes."
        )
    )

    # Prototyping Highlight Section on HomePage
    prototyping_highlight_badge = models.CharField(
        max_length=100, default="HARDWARE DEVELOPMENT DIVISION"
    )
    prototyping_highlight_title = models.CharField(
        max_length=200,
        default="Turn Your Hardware Concept Into a Tested Physical Prototype",
    )
    prototyping_highlight_body = models.TextField(
        default=(
            "Need a custom IoT controller, sensor node, mechatronic assembly, or low-volume production run? "
            "Our Maadi R&D lab bridges schematic capture, CAD modeling, 3D fabrication, and embedded firmware."
        )
    )
    prototyping_capabilities = StreamField(
        [("capability", CapabilityBlock())],
        use_json_field=True,
        blank=True,
    )
    prototyping_cta_text = models.CharField(
        max_length=80, default="Explore Prototyping Services"
    )
    prototyping_cta_url = models.CharField(max_length=200, default="/prototyping")

    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [
                FieldPanel("hero_badge"),
                FieldPanel("hero_title"),
                FieldPanel("hero_subtitle"),
                FieldPanel("hero_primary_cta_text"),
                FieldPanel("hero_primary_cta_url"),
                FieldPanel("hero_secondary_cta_text"),
                FieldPanel("hero_secondary_cta_url"),
                FieldPanel("hero_image"),
                FieldPanel("hero_image_url"),
            ],
            heading="Hero Banner",
        ),
        InlinePanel("key_stats", label="Key Lab Statistics"),
        MultiFieldPanel(
            [
                FieldPanel("mission_heading"),
                FieldPanel("mission_summary"),
                FieldPanel("stem_pillar_title"),
                FieldPanel("stem_pillar_description"),
                FieldPanel("hardware_pillar_title"),
                FieldPanel("hardware_pillar_description"),
            ],
            heading="Dual-Pillar Mission (STEM Education + Hardware R&D)",
        ),
        InlinePanel("featured_course_links", label="Featured Youth Courses"),
        MultiFieldPanel(
            [
                FieldPanel("prototyping_highlight_badge"),
                FieldPanel("prototyping_highlight_title"),
                FieldPanel("prototyping_highlight_body"),
                FieldPanel("prototyping_capabilities"),
                FieldPanel("prototyping_cta_text"),
                FieldPanel("prototyping_cta_url"),
            ],
            heading="Hardware Prototyping Highlight",
        ),
    ]

    @property
    def featured_courses(self):
        linked = [
            item.course_summary
            for item in self.featured_course_links.select_related("course").all()
            if item.course and item.course.live
        ]
        if linked:
            return linked
        courses = CoursePage.objects.live().filter(is_featured=True)[:8]
        return [c.to_card_dict() for c in courses]

    @property
    def featured_projects(self):
        projects = ProjectPage.objects.live()[:4]
        return [p.to_card_dict() for p in projects]

    @property
    def approved_testimonials(self):
        return [
            t.to_api_dict()
            for t in Testimonial.objects.filter(is_approved=True)[:8]
        ]

    api_fields = [
        APIField("hero_badge"),
        APIField("hero_title"),
        APIField("hero_subtitle"),
        APIField("hero_primary_cta_text"),
        APIField("hero_primary_cta_url"),
        APIField("hero_secondary_cta_text"),
        APIField("hero_secondary_cta_url"),
        APIField("hero_image", serializer=ImageSerializedField()),
        APIField("hero_image_url"),
        APIField("key_stats"),
        APIField("mission_heading"),
        APIField("mission_summary"),
        APIField("stem_pillar_title"),
        APIField("stem_pillar_description"),
        APIField("hardware_pillar_title"),
        APIField("hardware_pillar_description"),
        APIField("featured_course_links"),
        APIField("featured_courses"),
        APIField("featured_projects"),
        APIField("prototyping_highlight_badge"),
        APIField("prototyping_highlight_title"),
        APIField("prototyping_highlight_body"),
        APIField("prototyping_capabilities"),
        APIField("prototyping_cta_text"),
        APIField("prototyping_cta_url"),
        APIField("approved_testimonials"),
    ]


# =============================================================================
# 3. CourseIndexPage & CoursePage (Kids & Teens Tracks)
# =============================================================================
class CourseIndexPage(Page):
    max_count = 1
    subpage_types = ["home.CoursePage"]

    subtitle = models.TextField(
        default=(
            "Hands-on robotics, electronics, coding, and AI engineering tracks for kids and teens "
            "at our Maadi lab. Grouped by age (6–9, 10–13, 14–18) with small mentor-led cohorts."
        )
    )
    intro_body = RichTextField(
        blank=True,
        default=(
            "<p>Every student builds and programs real physical hardware in every session. "
            "Our progressive curriculum takes students from foundational mechanics and block logic "
            "all the way to C++ microcontroller firmware, custom PCB design, and autonomous robotics competitions.</p>"
        ),
    )
    age_tracks_overview = StreamField(
        [("age_track", AgeTrackSummaryBlock())],
        use_json_field=True,
        blank=True,
    )

    content_panels = Page.content_panels + [
        FieldPanel("subtitle"),
        FieldPanel("intro_body"),
        FieldPanel("age_tracks_overview"),
    ]

    @property
    def courses(self):
        return [
            course.to_card_dict(include_syllabus=True)
            for course in CoursePage.objects.live().child_of(self)
        ]

    api_fields = [
        APIField("subtitle"),
        APIField("intro_body"),
        APIField("age_tracks_overview"),
        APIField("courses"),
    ]


class CourseSyllabusModule(Orderable):
    page = ParentalKey(
        "home.CoursePage",
        on_delete=models.CASCADE,
        related_name="syllabus_modules",
    )
    week_number = models.PositiveSmallIntegerField(default=1)
    week_label = models.CharField(max_length=50, default="Week 1")
    title = models.CharField(max_length=180)
    lesson_summary = models.TextField()
    hands_on_build = models.CharField(
        max_length=220,
        help_text="Physical robot, circuit, or mechanism built during this week",
    )
    key_concepts = models.CharField(
        max_length=255,
        blank=True,
        help_text="Comma-separated engineering & coding concepts covered",
    )

    panels = [
        FieldPanel("week_number"),
        FieldPanel("week_label"),
        FieldPanel("title"),
        FieldPanel("lesson_summary"),
        FieldPanel("hands_on_build"),
        FieldPanel("key_concepts"),
    ]

    api_fields = [
        APIField("week_number"),
        APIField("week_label"),
        APIField("title"),
        APIField("lesson_summary"),
        APIField("hands_on_build"),
        APIField("key_concepts"),
    ]

    def to_dict(self):
        return {
            "id": self.id,
            "week_number": self.week_number,
            "week_label": self.week_label,
            "title": self.title,
            "lesson_summary": self.lesson_summary,
            "hands_on_build": self.hands_on_build,
            "key_concepts": self.key_concepts,
        }


class CoursePage(Page):
    parent_page_types = ["home.CourseIndexPage", "home.HomePage"]

    TRACK_CATEGORY_CHOICES = [
        ("robotics", "Robotics & Electronics"),
        ("python", "Python & Coding"),
    ]

    AGE_GROUP_CHOICES = [
        ("Ages 6-9", "Ages 6-9 (Junior Builders)"),
        ("Ages 7-11", "Ages 7-11 (Level 1 Starters)"),
        ("Ages 8-12", "Ages 8-12 (Junior Coders)"),
        ("Ages 9-14", "Ages 9-14 (Level 2 Explorers)"),
        ("Ages 10-15", "Ages 10-15 (Intermediate Builders)"),
        ("Ages 11-17", "Ages 11-17 (Level 3 Innovators)"),
        ("Ages 12-18", "Ages 12-18 (Teen AI & Robotics)"),
        ("Ages 10-13", "Ages 10-13 (Core Engineers)"),
        ("Ages 14-18", "Ages 14-18 (Advanced Track)"),
    ]

    SKILL_LEVEL_CHOICES = [
        ("Level 1 - Beginner", "Level 1 - Beginner"),
        ("Level 2 - Intermediate", "Level 2 - Intermediate"),
        ("Level 3 - Advanced", "Level 3 - Advanced"),
        ("Beginner", "Beginner"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced"),
    ]

    track_category = models.CharField(
        max_length=30, choices=TRACK_CATEGORY_CHOICES, default="robotics"
    )
    level_badge = models.CharField(max_length=40, default="Level 1")
    subtitle = models.CharField(max_length=220, blank=True)
    short_summary = models.TextField(
        help_text="Concise 1-2 sentence summary for course cards and OpenGraph meta description"
    )
    description = RichTextField(blank=True)
    age_group = models.CharField(
        max_length=40, choices=AGE_GROUP_CHOICES, default="Ages 10-13"
    )
    skill_level = models.CharField(
        max_length=40, choices=SKILL_LEVEL_CHOICES, default="Beginner"
    )
    duration = models.CharField(max_length=80, default="8 Weeks (16 Hours)")
    session_format = models.CharField(
        max_length=120, default="2 Hours / Week • Max 8 Students per Lab Mentor"
    )
    price = models.CharField(max_length=60, default="3,800 EGP")
    hardware_kit = models.CharField(
        max_length=180,
        default="Arduino UNO R4 + Custom Sensor Shield",
        help_text="e.g., Arduino, LEGO Spike Prime, Raspberry Pi 5, Custom PCBs",
    )
    coding_environment = models.CharField(
        max_length=140,
        blank=True,
        default="C/C++ (Arduino IDE) & Block-to-Text Bridge",
    )
    cover_image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    cover_image_url = models.CharField(
        max_length=500,
        blank=True,
        help_text="Image path (/images/gallery/...) or full https:// URL for cards & OpenGraph previews",
    )
    is_featured = models.BooleanField(default=True)
    learning_outcomes = StreamField(
        [("outcome", blocks.CharBlock(max_length=220))],
        use_json_field=True,
        blank=True,
    )
    syllabus_stream = StreamField(
        [("module", SyllabusModuleBlock())],
        use_json_field=True,
        blank=True,
        help_text="Optional StreamField syllabus (in addition to InlinePanel syllabus_modules)",
    )

    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [
                FieldPanel("track_category"),
                FieldPanel("level_badge"),
                FieldPanel("subtitle"),
                FieldPanel("age_group"),
                FieldPanel("skill_level"),
                FieldPanel("duration"),
                FieldPanel("session_format"),
                FieldPanel("price"),
                FieldPanel("hardware_kit"),
                FieldPanel("coding_environment"),
                FieldPanel("is_featured"),
            ],
            heading="Course Track Metadata",
        ),
        MultiFieldPanel(
            [
                FieldPanel("short_summary"),
                FieldPanel("description"),
                FieldPanel("learning_outcomes"),
            ],
            heading="Course Overview & Outcomes",
        ),
        MultiFieldPanel(
            [
                FieldPanel("cover_image"),
                FieldPanel("cover_image_url"),
            ],
            heading="Cover Image (Card & OpenGraph)",
        ),
        InlinePanel("syllabus_modules", label="Week-by-Week Syllabus Module"),
        FieldPanel("syllabus_stream"),
    ]

    @property
    def cover_image_resolved_url(self):
        if self.cover_image:
            try:
                return self.cover_image.file.url
            except Exception:
                pass
        return self.cover_image_url or ""

    def to_card_dict(self, include_syllabus=False):
        data = {
            "id": self.id,
            "title": self.title,
            "slug": self.slug,
            "track_category": self.track_category,
            "level_badge": self.level_badge,
            "subtitle": self.subtitle,
            "short_summary": self.short_summary,
            "description": self.description,
            "age_group": self.age_group,
            "skill_level": self.skill_level,
            "duration": self.duration,
            "session_format": self.session_format,
            "price": self.price,
            "hardware_kit": self.hardware_kit,
            "coding_environment": self.coding_environment,
            "cover_image": ImageSerializedField().to_representation(self.cover_image),
            "cover_image_url": self.cover_image_resolved_url,
            "is_featured": self.is_featured,
            "learning_outcomes": [block.value for block in self.learning_outcomes],
        }
        if include_syllabus:
            data["syllabus_modules"] = [
                m.to_dict() for m in self.syllabus_modules.all()
            ]
        return data

    api_fields = [
        APIField("track_category"),
        APIField("level_badge"),
        APIField("subtitle"),
        APIField("short_summary"),
        APIField("description"),
        APIField("age_group"),
        APIField("skill_level"),
        APIField("duration"),
        APIField("session_format"),
        APIField("price"),
        APIField("hardware_kit"),
        APIField("coding_environment"),
        APIField("cover_image", serializer=ImageSerializedField()),
        APIField("cover_image_url"),
        APIField("cover_image_resolved_url"),
        APIField("is_featured"),
        APIField("learning_outcomes"),
        APIField("syllabus_modules"),
        APIField("syllabus_stream"),
    ]


# =============================================================================
# 4. PrototypingPage (Hardware Development & Rapid Prototyping Services)
# =============================================================================
class PrototypingServiceItem(Orderable):
    page = ParentalKey(
        "home.PrototypingPage",
        on_delete=models.CASCADE,
        related_name="prototyping_services",
    )
    service_code = models.CharField(max_length=40, default="PCB-01")
    title = models.CharField(max_length=160)
    summary = models.TextField()
    technical_capabilities = models.CharField(
        max_length=255,
        help_text="e.g., Up to 8-layer FR4/Flex PCBs, Altium & KiCad, DFM/DFA Verification",
    )
    deliverables = models.CharField(
        max_length=255,
        help_text="e.g., Schematics, Gerber/ODB++, BOM, Pick-and-Place, Assembled Boards",
    )
    typical_turnaround = models.CharField(max_length=80, default="5–10 Business Days")
    icon_name = models.CharField(max_length=40, default="cpu")

    panels = [
        FieldPanel("service_code"),
        FieldPanel("title"),
        FieldPanel("summary"),
        FieldPanel("technical_capabilities"),
        FieldPanel("deliverables"),
        FieldPanel("typical_turnaround"),
        FieldPanel("icon_name"),
    ]

    api_fields = [
        APIField("service_code"),
        APIField("title"),
        APIField("summary"),
        APIField("technical_capabilities"),
        APIField("deliverables"),
        APIField("typical_turnaround"),
        APIField("icon_name"),
    ]


class PrototypingProcessStep(Orderable):
    page = ParentalKey(
        "home.PrototypingPage",
        on_delete=models.CASCADE,
        related_name="process_steps",
    )
    step_number = models.PositiveSmallIntegerField(default=1)
    phase_title = models.CharField(max_length=140)
    description = models.TextField()
    key_output = models.CharField(max_length=180)

    panels = [
        FieldPanel("step_number"),
        FieldPanel("phase_title"),
        FieldPanel("description"),
        FieldPanel("key_output"),
    ]

    api_fields = [
        APIField("step_number"),
        APIField("phase_title"),
        APIField("description"),
        APIField("key_output"),
    ]


class CompletedHardwareProject(Orderable):
    page = ParentalKey(
        "home.PrototypingPage",
        on_delete=models.CASCADE,
        related_name="completed_hardware_projects",
    )
    title = models.CharField(max_length=180)
    client_industry = models.CharField(
        max_length=120, help_text="e.g., Smart Agriculture / Industrial IoT / MedTech"
    )
    challenge = models.TextField()
    solution = models.TextField()
    technologies_used = models.CharField(
        max_length=240,
        help_text="e.g., STM32WL LoRaWAN, 4-Layer Custom PCB, IP67 SLA/CNC Enclosure",
    )
    image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    image_url = models.CharField(max_length=500, blank=True)

    panels = [
        FieldPanel("title"),
        FieldPanel("client_industry"),
        FieldPanel("challenge"),
        FieldPanel("solution"),
        FieldPanel("technologies_used"),
        FieldPanel("image"),
        FieldPanel("image_url"),
    ]

    api_fields = [
        APIField("title"),
        APIField("client_industry"),
        APIField("challenge"),
        APIField("solution"),
        APIField("technologies_used"),
        APIField("image", serializer=ImageSerializedField()),
        APIField("image_url"),
    ]


class PrototypingPage(Page):
    max_count = 1

    hero_badge = models.CharField(
        max_length=100, default="CUSTOM HARDWARE R&D & RAPID PROTOTYPING — MAADI"
    )
    subtitle = models.TextField(
        default=(
            "Full-cycle hardware engineering for startups, university researchers, and industrial teams. "
            "We design, fabricate, assemble, and test custom PCBs, embedded firmware, CAD mechanics, and 3D-printed enclosures."
        )
    )
    overview = RichTextField(
        blank=True,
        default=(
            "<p>Our Maadi hardware development division bridges the gap between early proof-of-concept "
            "breadboards and rugged, production-ready hardware. Whether you need a single custom PCB "
            "or a complete mechatronic product prototype, our engineers handle electronics, firmware, and mechanical fabrication in-house.</p>"
        ),
    )
    lab_machinery = StreamField(
        [("machine", EquipmentMachineBlock())],
        use_json_field=True,
        blank=True,
    )
    whatsapp_inquiry_message = models.CharField(
        max_length=255,
        default="Hello Robotics Lab Maadi! I'd like to discuss a custom hardware prototyping / PCB / 3D printing project.",
    )

    content_panels = Page.content_panels + [
        FieldPanel("hero_badge"),
        FieldPanel("subtitle"),
        FieldPanel("overview"),
        InlinePanel("prototyping_services", label="Hardware Prototyping Service"),
        InlinePanel("process_steps", label="R&D Process Step"),
        InlinePanel(
            "completed_hardware_projects", label="Completed Hardware Portfolio Item"
        ),
        FieldPanel("lab_machinery"),
        FieldPanel("whatsapp_inquiry_message"),
    ]

    api_fields = [
        APIField("hero_badge"),
        APIField("subtitle"),
        APIField("overview"),
        APIField("prototyping_services"),
        APIField("process_steps"),
        APIField("completed_hardware_projects"),
        APIField("lab_machinery"),
        APIField("whatsapp_inquiry_message"),
    ]


# =============================================================================
# 5. ProjectIndexPage & ProjectPage (Showcase & Competitions)
# =============================================================================
class ProjectIndexPage(Page):
    max_count = 1
    subpage_types = ["home.ProjectPage"]

    subtitle = models.TextField(
        default=(
            "Explore autonomous robots built by our Maadi students, national & regional robotics "
            "competition winners, and custom R&D hardware prototypes."
        )
    )
    intro = RichTextField(blank=True)

    content_panels = Page.content_panels + [
        FieldPanel("subtitle"),
        FieldPanel("intro"),
    ]

    @property
    def projects(self):
        return [
            project.to_card_dict(include_gallery=True)
            for project in ProjectPage.objects.live().child_of(self)
        ]

    api_fields = [
        APIField("subtitle"),
        APIField("intro"),
        APIField("projects"),
    ]


class ProjectGalleryItem(Orderable):
    page = ParentalKey(
        "home.ProjectPage",
        on_delete=models.CASCADE,
        related_name="project_gallery",
    )
    image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    image_url = models.CharField(max_length=500, blank=True)
    caption = models.CharField(max_length=220, blank=True)
    alt_text = models.CharField(max_length=160, blank=True)

    panels = [
        FieldPanel("image"),
        FieldPanel("image_url"),
        FieldPanel("caption"),
        FieldPanel("alt_text"),
    ]

    api_fields = [
        APIField("image", serializer=ImageSerializedField()),
        APIField("image_url"),
        APIField("caption"),
        APIField("alt_text"),
    ]

    def to_dict(self):
        img_data = ImageSerializedField().to_representation(self.image)
        return {
            "id": self.id,
            "image": img_data,
            "image_url": (img_data["url"] if img_data else self.image_url),
            "caption": self.caption,
            "alt_text": self.alt_text or self.caption,
        }


class ProjectTeamMember(Orderable):
    page = ParentalKey(
        "home.ProjectPage",
        on_delete=models.CASCADE,
        related_name="team_members",
    )
    member_name = models.CharField(max_length=120)
    role = models.CharField(max_length=120, help_text="e.g., Embedded Firmware & PID Control")
    age_or_division = models.CharField(max_length=80, blank=True, help_text="e.g., Age 15 • Senior Track")

    panels = [
        FieldPanel("member_name"),
        FieldPanel("role"),
        FieldPanel("age_or_division"),
    ]

    api_fields = [
        APIField("member_name"),
        APIField("role"),
        APIField("age_or_division"),
    ]

    def to_dict(self):
        return {
            "id": self.id,
            "member_name": self.member_name,
            "role": self.role,
            "age_or_division": self.age_or_division,
        }


class ProjectPage(Page):
    parent_page_types = ["home.ProjectIndexPage", "home.HomePage"]

    CATEGORY_CHOICES = [
        ("student_build", "Student Robotics Build"),
        ("competition_award", "Robotics Competition Award"),
        ("lab_rd", "Lab R&D Hardware Prototype"),
    ]

    project_category = models.CharField(
        max_length=40, choices=CATEGORY_CHOICES, default="student_build"
    )
    short_summary = models.TextField(
        help_text="Concise project overview for cards and OpenGraph meta description"
    )
    description = RichTextField(blank=True)
    award_title = models.CharField(
        max_length=180,
        blank=True,
        help_text="e.g., 1st Place National Winner — WRO Future Innovators",
    )
    competition_name = models.CharField(max_length=160, blank=True)
    age_or_track = models.CharField(
        max_length=100, blank=True, default="Ages 14-18 • Advanced Track"
    )
    mcu_platform = models.CharField(
        max_length=160,
        default="ESP32-S3 + Custom Motor Driver PCB",
    )
    sensors_and_actuators = models.CharField(
        max_length=220,
        blank=True,
        default="ToF Laser Ranging, IMU, High-Torque Planetary Encoded DC Motors",
    )
    fabrication_tech = models.CharField(
        max_length=200,
        blank=True,
        default="Custom 2-Layer PCB, PETG-CF 3D Printed Chassis, Laser-Cut Acrylic",
    )
    hardware_specs = StreamField(
        [("spec", HardwareSpecBlock())],
        use_json_field=True,
        blank=True,
    )
    video_embed_url = models.URLField(
        blank=True,
        help_text="YouTube or Vimeo embed URL (e.g., https://www.youtube.com/embed/...)",
    )
    cover_image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    cover_image_url = models.CharField(max_length=500, blank=True)

    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [
                FieldPanel("project_category"),
                FieldPanel("award_title"),
                FieldPanel("competition_name"),
                FieldPanel("age_or_track"),
            ],
            heading="Classification & Competition Info",
        ),
        MultiFieldPanel(
            [
                FieldPanel("short_summary"),
                FieldPanel("description"),
                FieldPanel("video_embed_url"),
            ],
            heading="Build Narrative & Video",
        ),
        MultiFieldPanel(
            [
                FieldPanel("mcu_platform"),
                FieldPanel("sensors_and_actuators"),
                FieldPanel("fabrication_tech"),
                FieldPanel("hardware_specs"),
            ],
            heading="Hardware & Engineering Specs",
        ),
        MultiFieldPanel(
            [
                FieldPanel("cover_image"),
                FieldPanel("cover_image_url"),
            ],
            heading="Cover Image (Card & OpenGraph)",
        ),
        InlinePanel("project_gallery", label="Project Gallery Image"),
        InlinePanel("team_members", label="Project Team Member"),
    ]

    @property
    def cover_image_resolved_url(self):
        if self.cover_image:
            try:
                return self.cover_image.file.url
            except Exception:
                pass
        return self.cover_image_url or ""

    def to_card_dict(self, include_gallery=False):
        data = {
            "id": self.id,
            "title": self.title,
            "slug": self.slug,
            "project_category": self.project_category,
            "project_category_display": self.get_project_category_display(),
            "short_summary": self.short_summary,
            "description": self.description,
            "award_title": self.award_title,
            "competition_name": self.competition_name,
            "age_or_track": self.age_or_track,
            "mcu_platform": self.mcu_platform,
            "sensors_and_actuators": self.sensors_and_actuators,
            "fabrication_tech": self.fabrication_tech,
            "hardware_specs": [
                {"label": b.value.get("label"), "value": b.value.get("value")}
                for b in self.hardware_specs
            ],
            "video_embed_url": self.video_embed_url,
            "cover_image": ImageSerializedField().to_representation(self.cover_image),
            "cover_image_url": self.cover_image_resolved_url,
            "team_members": [m.to_dict() for m in self.team_members.all()],
        }
        if include_gallery:
            data["project_gallery"] = [g.to_dict() for g in self.project_gallery.all()]
        return data

    api_fields = [
        APIField("project_category"),
        APIField("short_summary"),
        APIField("description"),
        APIField("award_title"),
        APIField("competition_name"),
        APIField("age_or_track"),
        APIField("mcu_platform"),
        APIField("sensors_and_actuators"),
        APIField("fabrication_tech"),
        APIField("hardware_specs"),
        APIField("video_embed_url"),
        APIField("cover_image", serializer=ImageSerializedField()),
        APIField("cover_image_url"),
        APIField("cover_image_resolved_url"),
        APIField("project_gallery"),
        APIField("team_members"),
    ]


# =============================================================================
# 6. AboutPage, FAQPage, and ContactPage (Maadi Branch)
# =============================================================================
class AboutLabZone(Orderable):
    page = ParentalKey(
        "home.AboutPage", on_delete=models.CASCADE, related_name="lab_zones"
    )
    zone_name = models.CharField(max_length=140)
    description = models.TextField()
    key_equipment = models.CharField(max_length=240)
    image_url = models.CharField(max_length=500, blank=True)

    panels = [
        FieldPanel("zone_name"),
        FieldPanel("description"),
        FieldPanel("key_equipment"),
        FieldPanel("image_url"),
    ]

    api_fields = [
        APIField("zone_name"),
        APIField("description"),
        APIField("key_equipment"),
        APIField("image_url"),
    ]


class AboutTeamMember(Orderable):
    page = ParentalKey(
        "home.AboutPage", on_delete=models.CASCADE, related_name="team_members"
    )
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=140)
    specialty = models.CharField(max_length=180)
    bio = models.TextField(blank=True)
    avatar_url = models.CharField(max_length=500, blank=True)

    panels = [
        FieldPanel("name"),
        FieldPanel("role"),
        FieldPanel("specialty"),
        FieldPanel("bio"),
        FieldPanel("avatar_url"),
    ]

    api_fields = [
        APIField("name"),
        APIField("role"),
        APIField("specialty"),
        APIField("bio"),
        APIField("avatar_url"),
    ]


class AboutPage(Page):
    max_count = 1

    subtitle = models.TextField(
        default=(
            "Founded in Maadi, Cairo, Robotics Lab is an engineering hub where young innovators "
            "learn real robotics and coding alongside professional hardware R&D engineers."
        )
    )
    story_heading = models.CharField(
        max_length=180,
        default="Built by Mechatronics & Embedded Engineers in Maadi",
    )
    story_body = RichTextField(
        blank=True,
        default=(
            "<p>We started Robotics Lab in Maadi with a clear conviction: kids and teens deserve "
            "more than superficial screen-time coding, and Egyptian hardware innovators deserve a local "
            "rapid-prototyping partner that understands PCB design, firmware, and precision fabrication.</p>"
        ),
    )
    mission_statement = models.TextField(
        default=(
            "To cultivate Egypt's next generation of robotics engineers through hands-on STEM education "
            "while accelerating hardware innovation through accessible rapid prototyping."
        )
    )
    vision_statement = models.TextField(
        default=(
            "To be Cairo's leading creator space where a 10-year-old building their first autonomous rover "
            "and a startup founder testing a 6-layer IoT PCB share the same culture of engineering excellence."
        )
    )

    content_panels = Page.content_panels + [
        FieldPanel("subtitle"),
        FieldPanel("story_heading"),
        FieldPanel("story_body"),
        FieldPanel("mission_statement"),
        FieldPanel("vision_statement"),
        InlinePanel("lab_zones", label="Maadi Lab Zone"),
        InlinePanel("team_members", label="Mentor / Hardware Engineer"),
    ]

    api_fields = [
        APIField("subtitle"),
        APIField("story_heading"),
        APIField("story_body"),
        APIField("mission_statement"),
        APIField("vision_statement"),
        APIField("lab_zones"),
        APIField("team_members"),
    ]


class FAQItem(Orderable):
    CATEGORY_CHOICES = [
        ("Kids & Teens Courses", "Kids & Teens Courses"),
        ("Hardware Prototyping", "Hardware Prototyping"),
        ("Booking & Pricing", "Booking & Pricing"),
        ("Maadi Branch & Schedule", "Maadi Branch & Schedule"),
    ]

    page = ParentalKey(
        "home.FAQPage", on_delete=models.CASCADE, related_name="faq_items"
    )
    category = models.CharField(
        max_length=60, choices=CATEGORY_CHOICES, default="Kids & Teens Courses"
    )
    question = models.CharField(max_length=255)
    answer = models.TextField()

    panels = [
        FieldPanel("category"),
        FieldPanel("question"),
        FieldPanel("answer"),
    ]

    api_fields = [
        APIField("category"),
        APIField("question"),
        APIField("answer"),
    ]


class FAQPage(Page):
    max_count = 1

    subtitle = models.TextField(
        default=(
            "Answers to common questions from parents, students, and hardware prototyping clients "
            "about our Maadi lab programs, age tracks, kits, and R&D turnaround."
        )
    )

    content_panels = Page.content_panels + [
        FieldPanel("subtitle"),
        InlinePanel("faq_items", label="FAQ Question & Answer"),
    ]

    api_fields = [
        APIField("subtitle"),
        APIField("faq_items"),
    ]


class ContactPage(Page):
    max_count = 1

    subtitle = models.TextField(
        default=(
            "Visit our Maadi lab to tour the robotics arena and fabrication stations, book a trial STEM session "
            "via WhatsApp, or discuss your custom hardware prototyping specifications."
        )
    )
    branch_name = models.CharField(
        max_length=140, default="Robotics Lab — Maadi Branch"
    )
    address = models.CharField(
        max_length=240, default="Maadi, Cairo, Egypt"
    )
    phone = models.CharField(max_length=60, default="+20 100 000 0000")
    whatsapp_number = models.CharField(
        max_length=40,
        default="201000000000",
        help_text="International format without '+' for direct wa.me links",
    )
    whatsapp_default_message = models.CharField(
        max_length=255,
        default="Hello Robotics Lab Maadi! I'd like to book a STEM trial session / inquire about hardware prototyping.",
    )
    email = models.EmailField(default="info@roboticslabmaadi.com")
    working_hours = models.CharField(
        max_length=180,
        default="Saturday – Thursday: 10:00 AM – 9:00 PM | Friday: 1:00 PM – 9:00 PM",
    )
    facebook_handle = models.CharField(max_length=100, default="RoboticsLabMaadi")
    facebook_url = models.URLField(
        default="https://www.facebook.com/RoboticsLabMaadi"
    )
    instagram_handle = models.CharField(max_length=100, default="Robotics_lab_maadi")
    instagram_url = models.URLField(
        default="https://www.instagram.com/Robotics_lab_maadi"
    )
    google_maps_url = models.URLField(
        default="https://maps.google.com/?q=Maadi,Cairo,Egypt"
    )
    google_maps_embed_url = models.URLField(
        blank=True,
        default="https://www.google.com/maps?q=Maadi,Cairo,Egypt&output=embed",
    )

    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [
                FieldPanel("subtitle"),
                FieldPanel("branch_name"),
                FieldPanel("address"),
                FieldPanel("working_hours"),
            ],
            heading="Maadi Branch Location",
        ),
        MultiFieldPanel(
            [
                FieldPanel("phone"),
                FieldPanel("whatsapp_number"),
                FieldPanel("whatsapp_default_message"),
                FieldPanel("email"),
            ],
            heading="Direct Contact & WhatsApp Booking Integration",
        ),
        MultiFieldPanel(
            [
                FieldPanel("facebook_handle"),
                FieldPanel("facebook_url"),
                FieldPanel("instagram_handle"),
                FieldPanel("instagram_url"),
                FieldPanel("google_maps_url"),
                FieldPanel("google_maps_embed_url"),
            ],
            heading="Social Media (Robotics_lab_maadi) & Google Maps",
        ),
    ]

    api_fields = [
        APIField("subtitle"),
        APIField("branch_name"),
        APIField("address"),
        APIField("phone"),
        APIField("whatsapp_number"),
        APIField("whatsapp_default_message"),
        APIField("email"),
        APIField("working_hours"),
        APIField("facebook_handle"),
        APIField("facebook_url"),
        APIField("instagram_handle"),
        APIField("instagram_url"),
        APIField("google_maps_url"),
        APIField("google_maps_embed_url"),
    ]
