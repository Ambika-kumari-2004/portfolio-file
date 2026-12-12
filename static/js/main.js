document.addEventListener('DOMContentLoaded', () => {
    const navbar = document.getElementById('navbar');
    const navToggle = document.getElementById('nav-toggle');
    const navMenu = document.getElementById('nav-menu');
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('section[id]');
    const backToTop = document.getElementById('back-to-top');

    // Mobile menu toggle
    if (navToggle && navMenu) {
        navToggle.addEventListener('click', () => {
            const isOpen = navMenu.classList.toggle('is-open');
            navToggle.setAttribute('aria-expanded', String(isOpen));
            navToggle.innerHTML = isOpen
                ? '<i class="fa-solid fa-xmark"></i>'
                : '<i class="fa-solid fa-bars"></i>';
        });

        navLinks.forEach((link) => {
            link.addEventListener('click', () => {
                navMenu.classList.remove('is-open');
                navToggle.setAttribute('aria-expanded', 'false');
                navToggle.innerHTML = '<i class="fa-solid fa-bars"></i>';
            });
        });
    }

    // Navbar scroll styling & back-to-top visibility
    const handleScroll = () => {
        if (navbar) {
            navbar.classList.toggle('scrolled', window.scrollY > 24);
        }
        if (backToTop) {
            backToTop.classList.toggle('visible', window.scrollY > 420);
        }
    };
    window.addEventListener('scroll', handleScroll, { passive: true });
    handleScroll();

    if (backToTop) {
        backToTop.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // Active section link highlight
    if (sections.length && navLinks.length) {
        const sectionObserver = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        const id = entry.target.getAttribute('id');
                        navLinks.forEach((link) => {
                            const href = link.getAttribute('href');
                            link.classList.toggle('active', href === `#${id}`);
                        });
                    }
                });
            },
            { rootMargin: '-35% 0px -55% 0px', threshold: 0.05 }
        );
        sections.forEach((section) => sectionObserver.observe(section));
    }

    // Scroll reveal animations
    const revealItems = document.querySelectorAll('.reveal');
    if (revealItems.length) {
        const revealObserver = new IntersectionObserver(
            (entries, observer) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('is-visible');
                        observer.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.12 }
        );
        revealItems.forEach((item) => revealObserver.observe(item));
    }

    // Animate skill progress bars when skills section enters viewport
    const progressBars = document.querySelectorAll('.progress[data-width]');
    if (progressBars.length) {
        const skillObserver = new IntersectionObserver(
            (entries, observer) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        const bar = entry.target;
                        bar.style.width = bar.dataset.width;
                        observer.unobserve(bar);
                    }
                });
            },
            { threshold: 0.25 }
        );
        progressBars.forEach((bar) => skillObserver.observe(bar));
    }

    // Message textarea character counter
    const messageField = document.getElementById('contact-message');
    const charCounter = document.getElementById('char-count');
    if (messageField && charCounter) {
        const updateCount = () => {
            charCounter.textContent = `${messageField.value.length} / 400`;
        };
        messageField.addEventListener('input', updateCount);
        updateCount();
    }

    // Copy email button
    const copyButtons = document.querySelectorAll('[data-copy]');
    copyButtons.forEach((btn) => {
        btn.addEventListener('click', async () => {
            const text = btn.dataset.copy;
            if (!text || !navigator.clipboard) return;
            try {
                await navigator.clipboard.writeText(text);
                const original = btn.innerHTML;
                btn.innerHTML = '<i class="fa-solid fa-check"></i> Copied';
                setTimeout(() => {
                    btn.innerHTML = original;
                }, 1800);
            } catch {
                // Clipboard unavailable; mailto link remains usable
            }
        });
    });

    // Dismissible alert banners
    document.querySelectorAll('.alert-close').forEach((btn) => {
        btn.addEventListener('click', () => {
            const alert = btn.closest('.alert');
            if (alert) alert.remove();
        });
    });

    // Project detail modal
    const modal = document.getElementById('project-modal');
    const modalTitle = document.getElementById('modal-title');
    const modalCategory = document.getElementById('modal-category');
    const modalDescription = document.getElementById('modal-description');
    const modalHighlights = document.getElementById('modal-highlights');
    const modalStack = document.getElementById('modal-stack');
    const modalClose = document.getElementById('modal-close');

    const closeModal = () => {
        if (!modal) return;
        modal.classList.remove('is-open');
        modal.setAttribute('aria-hidden', 'true');
        document.body.style.overflow = '';
    };

    document.querySelectorAll('[data-project-modal]').forEach((trigger) => {
        trigger.addEventListener('click', () => {
            if (!modal) return;
            modalTitle.textContent = trigger.dataset.title || '';
            modalCategory.textContent = trigger.dataset.category || '';
            modalDescription.textContent = trigger.dataset.description || '';

            modalHighlights.innerHTML = '';
            (trigger.dataset.highlights || '')
                .split('|')
                .filter(Boolean)
                .forEach((item) => {
                    const li = document.createElement('li');
                    li.textContent = item.trim();
                    modalHighlights.appendChild(li);
                });

            modalStack.innerHTML = '';
            (trigger.dataset.stack || '')
                .split(',')
                .filter(Boolean)
                .forEach((tech) => {
                    const span = document.createElement('span');
                    span.className = 'tech-pill';
                    span.textContent = tech.trim();
                    modalStack.appendChild(span);
                });

            modal.classList.add('is-open');
            modal.setAttribute('aria-hidden', 'false');
            document.body.style.overflow = 'hidden';
        });
    });

    if (modalClose) modalClose.addEventListener('click', closeModal);
    if (modal) {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) closeModal();
        });
    }
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') closeModal();
    });

    // Scroll to section after server-side validation error
    const scrollTarget = document.body.dataset.scrollTo;
    if (scrollTarget) {
        const el = document.getElementById(scrollTarget);
        if (el) {
            el.scrollIntoView({ behavior: 'smooth' });
        }
    }
});
