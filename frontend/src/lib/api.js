/**
 * Central Cache-Busted API Client for Robotics Lab (Maadi)
 * Connects the Astro SSR frontend on Vercel to the Wagtail CMS API v2 on Render.
 *
 * Guarantees real-time synchronization by:
 * 1. Reading PUBLIC_API_URL from environment variables.
 * 2. Appending `?t=${Date.now()}` to every request URL.
 * 3. Passing `{ cache: 'no-store' }` and strict no-cache headers on every fetch call.
 */

import {
  FALLBACK_ABOUT,
  FALLBACK_CONTACT,
  FALLBACK_COURSES,
  FALLBACK_FAQ,
  FALLBACK_HOME,
  FALLBACK_PROJECTS,
  FALLBACK_PROTOTYPING,
  FALLBACK_TESTIMONIALS,
  GALLERY_PHOTOS,
} from './fallbackData.js';

export {
  FALLBACK_ABOUT,
  FALLBACK_CONTACT,
  FALLBACK_COURSES,
  FALLBACK_FAQ,
  FALLBACK_HOME,
  FALLBACK_PROJECTS,
  FALLBACK_PROTOTYPING,
  FALLBACK_TESTIMONIALS,
  GALLERY_PHOTOS,
};

const RAW_API_URL = import.meta.env.PUBLIC_API_URL || 'http://127.0.0.1:8000';

export const API_BASE_URL = RAW_API_URL.replace(/\/+$/, '');

export const DEFAULT_WHATSAPP_NUMBER =
  import.meta.env.PUBLIC_WHATSAPP_NUMBER || '201000000000';

export function buildApiUrl(path, queryParams = {}) {
  const cleanPath = path.startsWith('/') ? path : `/${path}`;
  const url = new URL(`${API_BASE_URL}${cleanPath}`);

  Object.entries(queryParams).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== '') {
      url.searchParams.set(key, String(value));
    }
  });

  url.searchParams.set('t', String(Date.now()));
  return url.toString();
}

export async function fetchWagtail(path, queryParams = {}) {
  const url = buildApiUrl(path, queryParams);

  const response = await fetch(url, {
    method: 'GET',
    cache: 'no-store',
    headers: {
      Accept: 'application/json',
      'Cache-Control': 'no-cache, no-store, must-revalidate',
      Pragma: 'no-cache',
    },
  });

  if (!response.ok) {
    throw new Error(`Wagtail API error (${response.status}) for ${url}`);
  }

  return await response.json();
}

/**
 * Resolves Wagtail media files, frontend `/images/...` public assets, or external URLs.
 */
export function resolveMediaUrl(imageField, fallbackUrl = '') {
  const defaultImg = '/images/gallery/hero-fun-robotics.jpg';

  let rawUrl = '';
  if (typeof imageField === 'string') {
    rawUrl = imageField;
  } else if (imageField && typeof imageField === 'object') {
    rawUrl =
      imageField.url ||
      imageField.download_url ||
      imageField?.meta?.download_url ||
      '';
  }

  if (!rawUrl) {
    rawUrl = fallbackUrl || defaultImg;
  }

  if (rawUrl.startsWith('http://') || rawUrl.startsWith('https://')) {
    return rawUrl;
  }

  // Frontend public gallery assets live directly under `/images/...`
  if (rawUrl.startsWith('/images/')) {
    return rawUrl;
  }

  return `${API_BASE_URL}${rawUrl.startsWith('/') ? '' : '/'}${rawUrl}`;
}

export function normalizeCourse(raw) {
  if (!raw) return null;
  const slug = raw.slug || raw?.meta?.slug || '';

  let syllabusModules = [];
  if (Array.isArray(raw.syllabus_modules) && raw.syllabus_modules.length > 0) {
    syllabusModules = raw.syllabus_modules.map((mod, index) => ({
      week_number: mod.week_number || index + 1,
      week_label: mod.week_label || `Sessions ${index * 2 + 1}–${index * 2 + 2}`,
      title: mod.title || '',
      lesson_summary: mod.lesson_summary || '',
      hands_on_build: mod.hands_on_build || '',
      key_concepts: mod.key_concepts || '',
    }));
  } else if (Array.isArray(raw.syllabus_stream) && raw.syllabus_stream.length > 0) {
    syllabusModules = raw.syllabus_stream.map((block, index) => {
      const val = block.value || block;
      return {
        week_number: val.week_number || index + 1,
        week_label: val.week_label || `Session ${val.week_number || index + 1}`,
        title: val.title || '',
        lesson_summary: val.lesson_summary || '',
        hands_on_build: val.hands_on_build || '',
        key_concepts: val.key_concepts || '',
      };
    });
  }

  const outcomes = Array.isArray(raw.learning_outcomes)
    ? raw.learning_outcomes
        .map((item) => (typeof item === 'string' ? item : item?.value || ''))
        .filter(Boolean)
    : [];

  const inferredTrack =
    raw.track_category ||
    (String(raw.title || slug).toLowerCase().includes('python')
      ? 'python'
      : 'robotics');

  return {
    id: raw.id,
    track_category: inferredTrack,
    level_badge:
      raw.level_badge ||
      (inferredTrack === 'python' ? 'Python Track' : 'Robotics Track'),
    title: raw.title || 'Robotics & Coding Course',
    slug,
    subtitle: raw.subtitle || '',
    short_summary:
      raw.short_summary ||
      raw?.meta?.search_description ||
      'Hands-on Robotics & Python course for kids and teens at Robotics Lab Maadi.',
    description: raw.description || '',
    age_group: raw.age_group || 'Ages 8-14',
    skill_level: raw.skill_level || 'Level 1 - Beginner',
    duration: raw.duration || '12 Sessions',
    session_format:
      raw.session_format || 'Weekly Hands-On Lab Session • Small Groups',
    price: raw.price || 'Ask on WhatsApp',
    hardware_kit: raw.hardware_kit || 'RL Robotics & Coding Kit',
    coding_environment: raw.coding_environment || 'Arduino IDE / Python 3',
    cover_image_url: resolveMediaUrl(
      raw.cover_image,
      raw.cover_image_resolved_url || raw.cover_image_url
    ),
    is_featured: Boolean(raw.is_featured ?? true),
    learning_outcomes: outcomes,
    syllabus_modules: syllabusModules,
  };
}

export function normalizeProject(raw) {
  if (!raw) return null;
  const slug = raw.slug || raw?.meta?.slug || '';

  const gallery = Array.isArray(raw.project_gallery)
    ? raw.project_gallery.map((item, idx) => ({
        id: item.id || idx + 1,
        image_url: resolveMediaUrl(item.image, item.image_url),
        caption: item.caption || '',
        alt_text: item.alt_text || item.caption || raw.title,
      }))
    : [];

  const specs = Array.isArray(raw.hardware_specs)
    ? raw.hardware_specs
        .map((item) => {
          const val =
            item.value && typeof item.value === 'object' ? item.value : item;
          return {
            label: val.label || '',
            value: val.value || '',
          };
        })
        .filter((s) => s.label && s.value)
    : [];

  const team = Array.isArray(raw.team_members)
    ? raw.team_members.map((member) => ({
        member_name: member.member_name || '',
        role: member.role || '',
        age_or_division: member.age_or_division || '',
      }))
    : [];

  const categoryMap = {
    student_build: 'Student Robotics Build',
    competition_award: 'Classroom Highlights',
    lab_rd: 'Lab Hardware Prototype',
  };

  return {
    id: raw.id,
    title: raw.title || 'Robotics Build',
    slug,
    project_category: raw.project_category || 'student_build',
    project_category_display:
      raw.project_category_display ||
      categoryMap[raw.project_category] ||
      'Student Build',
    short_summary:
      raw.short_summary ||
      raw?.meta?.search_description ||
      'Built by students at Robotics Lab Maadi.',
    description: raw.description || '',
    award_title: raw.award_title || '',
    competition_name: raw.competition_name || '',
    age_or_track: raw.age_or_track || 'Robotics Lab Maadi',
    mcu_platform: raw.mcu_platform || 'Arduino Platform',
    sensors_and_actuators: raw.sensors_and_actuators || '',
    fabrication_tech: raw.fabrication_tech || '',
    hardware_specs: specs,
    video_embed_url: raw.video_embed_url || '',
    cover_image_url: resolveMediaUrl(
      raw.cover_image,
      raw.cover_image_resolved_url || raw.cover_image_url
    ),
    project_gallery: gallery,
    team_members: team,
  };
}

export async function getHomePage() {
  try {
    const data = await fetchWagtail('/api/v2/pages/', {
      type: 'home.HomePage',
      fields: '*',
    });
    const page = data?.items?.[0];
    if (!page) return FALLBACK_HOME;

    const capabilities = Array.isArray(page.prototyping_capabilities)
      ? page.prototyping_capabilities.map((b) => b.value || b)
      : FALLBACK_HOME.prototyping_capabilities;

    const featuredCourses =
      Array.isArray(page.featured_courses) && page.featured_courses.length > 0
        ? page.featured_courses.map(normalizeCourse)
        : FALLBACK_COURSES;

    const featuredProjects =
      Array.isArray(page.featured_projects) && page.featured_projects.length > 0
        ? page.featured_projects.map(normalizeProject)
        : FALLBACK_PROJECTS;

    const testimonials =
      Array.isArray(page.approved_testimonials) &&
      page.approved_testimonials.length > 0
        ? page.approved_testimonials
        : FALLBACK_TESTIMONIALS;

    return {
      ...FALLBACK_HOME,
      ...page,
      hero_image_url: resolveMediaUrl(
        page.hero_image,
        page.hero_image_url || FALLBACK_HOME.hero_image_url
      ),
      key_stats:
        Array.isArray(page.key_stats) && page.key_stats.length > 0
          ? page.key_stats
          : FALLBACK_HOME.key_stats,
      prototyping_capabilities: capabilities,
      featured_courses: featuredCourses,
      featured_projects: featuredProjects,
      approved_testimonials: testimonials,
    };
  } catch {
    return FALLBACK_HOME;
  }
}

export async function getCourses() {
  try {
    const data = await fetchWagtail('/api/v2/pages/', {
      type: 'home.CoursePage',
      fields: '*',
    });
    if (Array.isArray(data?.items) && data.items.length > 0) {
      return data.items.map(normalizeCourse);
    }
    return FALLBACK_COURSES;
  } catch {
    return FALLBACK_COURSES;
  }
}

export async function getCourseBySlug(slug) {
  if (!slug) return null;
  const cleanSlug = String(slug).trim();

  try {
    const data = await fetchWagtail('/api/v2/pages/', {
      type: 'home.CoursePage',
      slug: cleanSlug,
      fields: '*',
    });

    if (Array.isArray(data?.items) && data.items.length > 0) {
      const exactMatch = data.items.find(
        (item) => (item?.meta?.slug || item?.slug) === cleanSlug
      );
      if (exactMatch) {
        return normalizeCourse(exactMatch);
      }
    }
  } catch {
    // Fallback below
  }

  const fallbackMatch = FALLBACK_COURSES.find((c) => c.slug === cleanSlug);
  return fallbackMatch ? normalizeCourse(fallbackMatch) : null;
}

export async function getPrototypingPage() {
  try {
    const data = await fetchWagtail('/api/v2/pages/', {
      type: 'home.PrototypingPage',
      fields: '*',
    });
    const page = data?.items?.[0];
    if (!page) return FALLBACK_PROTOTYPING;

    const machines = Array.isArray(page.lab_machinery)
      ? page.lab_machinery.map((b) => b.value || b)
      : FALLBACK_PROTOTYPING.lab_machinery;

    const portfolio =
      Array.isArray(page.completed_hardware_projects) &&
      page.completed_hardware_projects.length > 0
        ? page.completed_hardware_projects.map((item) => ({
            ...item,
            image_url: resolveMediaUrl(item.image, item.image_url),
          }))
        : FALLBACK_PROTOTYPING.completed_hardware_projects;

    return {
      ...FALLBACK_PROTOTYPING,
      ...page,
      prototyping_services:
        Array.isArray(page.prototyping_services) &&
        page.prototyping_services.length > 0
          ? page.prototyping_services
          : FALLBACK_PROTOTYPING.prototyping_services,
      process_steps:
        Array.isArray(page.process_steps) && page.process_steps.length > 0
          ? page.process_steps
          : FALLBACK_PROTOTYPING.process_steps,
      completed_hardware_projects: portfolio,
      lab_machinery: machines,
    };
  } catch {
    return FALLBACK_PROTOTYPING;
  }
}

export async function getProjects() {
  try {
    const data = await fetchWagtail('/api/v2/pages/', {
      type: 'home.ProjectPage',
      fields: '*',
    });
    if (Array.isArray(data?.items) && data.items.length > 0) {
      return data.items.map(normalizeProject);
    }
    return FALLBACK_PROJECTS;
  } catch {
    return FALLBACK_PROJECTS;
  }
}

export async function getProjectBySlug(slug) {
  if (!slug) return null;
  const cleanSlug = String(slug).trim();

  try {
    const data = await fetchWagtail('/api/v2/pages/', {
      type: 'home.ProjectPage',
      slug: cleanSlug,
      fields: '*',
    });

    if (Array.isArray(data?.items) && data.items.length > 0) {
      const exactMatch = data.items.find(
        (item) => (item?.meta?.slug || item?.slug) === cleanSlug
      );
      if (exactMatch) {
        return normalizeProject(exactMatch);
      }
    }
  } catch {
    // Fallback below
  }

  const fallbackMatch = FALLBACK_PROJECTS.find((p) => p.slug === cleanSlug);
  return fallbackMatch ? normalizeProject(fallbackMatch) : null;
}

export async function getAboutPage() {
  try {
    const data = await fetchWagtail('/api/v2/pages/', {
      type: 'home.AboutPage',
      fields: '*',
    });
    const page = data?.items?.[0];
    if (!page) return FALLBACK_ABOUT;
    return {
      ...FALLBACK_ABOUT,
      ...page,
      lab_zones:
        Array.isArray(page.lab_zones) && page.lab_zones.length > 0
          ? page.lab_zones
          : FALLBACK_ABOUT.lab_zones,
      team_members:
        Array.isArray(page.team_members) && page.team_members.length > 0
          ? page.team_members
          : FALLBACK_ABOUT.team_members,
    };
  } catch {
    return FALLBACK_ABOUT;
  }
}

export async function getFAQPage() {
  try {
    const data = await fetchWagtail('/api/v2/pages/', {
      type: 'home.FAQPage',
      fields: '*',
    });
    const page = data?.items?.[0];
    if (!page) return FALLBACK_FAQ;
    return {
      ...FALLBACK_FAQ,
      ...page,
      faq_items:
        Array.isArray(page.faq_items) && page.faq_items.length > 0
          ? page.faq_items
          : FALLBACK_FAQ.faq_items,
    };
  } catch {
    return FALLBACK_FAQ;
  }
}

export async function getContactPage() {
  try {
    const data = await fetchWagtail('/api/v2/pages/', {
      type: 'home.ContactPage',
      fields: '*',
    });
    const page = data?.items?.[0];
    if (!page) return FALLBACK_CONTACT;
    return {
      ...FALLBACK_CONTACT,
      ...page,
    };
  } catch {
    return FALLBACK_CONTACT;
  }
}

export async function getApprovedTestimonials() {
  try {
    const data = await fetchWagtail('/api/v2/testimonials/');
    if (Array.isArray(data?.items) && data.items.length > 0) {
      return data.items.filter((t) => t.is_approved !== false);
    }
    return FALLBACK_TESTIMONIALS;
  } catch {
    return FALLBACK_TESTIMONIALS;
  }
}

export function buildWhatsAppLink(
  customMessage = '',
  whatsappNumber = DEFAULT_WHATSAPP_NUMBER
) {
  const cleanPhone = String(whatsappNumber || DEFAULT_WHATSAPP_NUMBER).replace(
    /[^0-9]/g,
    ''
  );
  const msg =
    customMessage ||
    "Hello Robotics Lab Maadi! I'd like to ask about your Kids Robotics & Python courses.";
  return `https://wa.me/${cleanPhone}?text=${encodeURIComponent(msg)}`;
}
