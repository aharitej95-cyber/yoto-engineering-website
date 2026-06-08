/* ===================================================================
   YOTO Engineering Solutions — front-end interactions
   - Sticky header shadow on scroll
   - Mobile navigation drawer
   - Scroll-reveal animations (IntersectionObserver)
   - Animated statistic counters
   - Testimonial carousel (auto + manual)
   - Gallery lightbox with keyboard + prev/next
   =================================================================== */
(function () {
    "use strict";

    /* ---------- Sticky header shadow ---------- */
    var header = document.querySelector(".site-header");
    function onScroll() {
        if (!header) return;
        header.classList.toggle("scrolled", window.scrollY > 12);
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    /* ---------- Mobile nav ---------- */
    var toggle = document.querySelector(".nav-toggle");
    var drawer = document.querySelector(".nav-mobile");
    if (toggle && drawer) {
        toggle.addEventListener("click", function () {
            drawer.classList.toggle("open");
        });
        drawer.querySelectorAll("a").forEach(function (a) {
            a.addEventListener("click", function () { drawer.classList.remove("open"); });
        });
    }

    /* ---------- Scroll reveal ---------- */
    var revealEls = document.querySelectorAll(".reveal");
    if ("IntersectionObserver" in window && revealEls.length) {
        var io = new IntersectionObserver(function (entries) {
            entries.forEach(function (e) {
                if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
            });
        }, { threshold: 0.12 });
        revealEls.forEach(function (el) { io.observe(el); });
    } else {
        revealEls.forEach(function (el) { el.classList.add("in"); });
    }

    /* ---------- Animated counters ---------- */
    function animateCount(el) {
        var target = parseFloat(el.getAttribute("data-target"));
        var decimals = parseInt(el.getAttribute("data-decimals") || "0", 10);
        var dur = 1400, start = null;
        function step(ts) {
            if (!start) start = ts;
            var p = Math.min((ts - start) / dur, 1);
            var eased = 1 - Math.pow(1 - p, 3);
            var val = target * eased;
            el.textContent = decimals ? val.toFixed(decimals) : Math.round(val).toLocaleString();
            if (p < 1) requestAnimationFrame(step);
            else el.textContent = decimals ? target.toFixed(decimals) : Math.round(target).toLocaleString();
        }
        requestAnimationFrame(step);
    }
    var counters = document.querySelectorAll("[data-target]");
    if ("IntersectionObserver" in window && counters.length) {
        var co = new IntersectionObserver(function (entries) {
            entries.forEach(function (e) {
                if (e.isIntersecting) { animateCount(e.target); co.unobserve(e.target); }
            });
        }, { threshold: 0.5 });
        counters.forEach(function (el) { co.observe(el); });
    } else {
        counters.forEach(animateCount);
    }

    /* ---------- Testimonial carousel ---------- */
    var slides = document.querySelectorAll(".tslide");
    var dots = document.querySelectorAll(".tdot");
    if (slides.length) {
        var idx = 0, timer;
        function show(n) {
            idx = (n + slides.length) % slides.length;
            slides.forEach(function (s, i) { s.classList.toggle("active", i === idx); });
            dots.forEach(function (d, i) { d.classList.toggle("active", i === idx); });
        }
        function next() { show(idx + 1); }
        function auto() { timer = setInterval(next, 6000); }
        dots.forEach(function (d, i) {
            d.addEventListener("click", function () { clearInterval(timer); show(i); auto(); });
        });
        show(0); auto();
    }

    /* ---------- Gallery lightbox ---------- */
    var items = Array.prototype.slice.call(document.querySelectorAll("[data-lightbox]"));
    if (items.length) {
        var lb = document.createElement("div");
        lb.className = "lightbox";
        lb.innerHTML =
            '<button class="lightbox__close" aria-label="Close">&times;</button>' +
            '<button class="lightbox__nav lightbox__prev" aria-label="Previous">&#8249;</button>' +
            '<img alt="">' +
            '<button class="lightbox__nav lightbox__next" aria-label="Next">&#8250;</button>';
        document.body.appendChild(lb);
        var lbImg = lb.querySelector("img");
        var current = 0;
        function open(i) {
            current = i;
            lbImg.src = items[i].getAttribute("data-lightbox");
            lb.classList.add("open");
            document.body.style.overflow = "hidden";
        }
        function close() { lb.classList.remove("open"); document.body.style.overflow = ""; }
        function move(d) { open((current + d + items.length) % items.length); }
        items.forEach(function (it, i) {
            it.addEventListener("click", function () { open(i); });
        });
        lb.querySelector(".lightbox__close").addEventListener("click", close);
        lb.querySelector(".lightbox__prev").addEventListener("click", function (e) { e.stopPropagation(); move(-1); });
        lb.querySelector(".lightbox__next").addEventListener("click", function (e) { e.stopPropagation(); move(1); });
        lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
        document.addEventListener("keydown", function (e) {
            if (!lb.classList.contains("open")) return;
            if (e.key === "Escape") close();
            if (e.key === "ArrowLeft") move(-1);
            if (e.key === "ArrowRight") move(1);
        });
    }

    /* ---------- Footer year (fallback) ---------- */
    var y = document.getElementById("js-year");
    if (y) y.textContent = new Date().getFullYear();
})();
