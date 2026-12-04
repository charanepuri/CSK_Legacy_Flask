// Counter animation triggered when scrolled into view
const counters = document.querySelectorAll(".counter");

function animateCounter(counter) {
    if (counter.dataset.animated) return;
    counter.dataset.animated = "true";

    const target = Number(counter.getAttribute("data-target")) || 0;
    const duration = 800;
    const startTime = performance.now();

    function tick(now) {
        const elapsed = now - startTime;
        const progress = Math.min(elapsed / duration, 1);
        counter.innerText = Math.round(target * progress);
        if (progress < 1) {
            requestAnimationFrame(tick);
        } else {
            counter.innerText = target;
        }
    }

    requestAnimationFrame(tick);
}

// Scroll reveal & counter observer
const reveals = document.querySelectorAll(".reveal");

if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver(
        (entries, observer) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("active");
                    observer.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.1 }
    );

    reveals.forEach((el) => revealObserver.observe(el));

    const counterObserver = new IntersectionObserver(
        (entries, observer) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    animateCounter(entry.target);
                    observer.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.25 }
    );

    counters.forEach((counter) => counterObserver.observe(counter));
} else {
    reveals.forEach((el) => el.classList.add("active"));
    counters.forEach((counter) => animateCounter(counter));
}

// Scroll-to-top button
const topBtn = document.getElementById("topBtn");

if (topBtn) {
    window.addEventListener("scroll", () => {
        const scrollTop = window.scrollY || document.documentElement.scrollTop;
        topBtn.style.display = scrollTop > 300 ? "block" : "none";
    });

    topBtn.addEventListener("click", () => {
        window.scrollTo({
            top: 0,
            behavior: "smooth",
        });
    });
}

// Gallery image preview lightbox modal
const previewModalEl = document.getElementById("imagePreviewModal");
const previewImgEl = document.getElementById("imagePreviewSrc");
const previewLabelEl = document.getElementById("imagePreviewLabel");

if (previewModalEl && previewImgEl && window.bootstrap) {
    const previewModal = new bootstrap.Modal(previewModalEl);
    document.querySelectorAll(".previewable-img").forEach((img) => {
        img.addEventListener("click", () => {
            previewImgEl.src = img.src;
            previewImgEl.alt = img.alt || "CSK Gallery Image";
            if (previewLabelEl) {
                previewLabelEl.textContent =
                    img.getAttribute("data-title") || img.alt || "CSK Gallery";
            }
            previewModal.show();
        });
    });
}
