document.addEventListener("DOMContentLoaded", () => {
  const header = document.getElementById("siteHeader");
  const mobileToggle = document.getElementById("mobileToggle");
  const mobileDrawer = document.getElementById("mobileDrawer");
  const navLinks = document.querySelectorAll(".nav-link");
  const tabBtns = document.querySelectorAll(".tab-btn");
  const tabPanels = document.querySelectorAll(".tab-panel");
  const externalSampleLink = document.getElementById("activeSampleExternal");

  // 1. Sticky Header Scroll State
  const handleScroll = () => {
    if (window.scrollY > 24) {
      header.classList.add("scrolled");
    } else {
      header.classList.remove("scrolled");
    }
  };
  window.addEventListener("scroll", handleScroll, { passive: true });
  handleScroll();

  // 2. Mobile Navigation Drawer
  if (mobileToggle && mobileDrawer) {
    mobileToggle.addEventListener("click", () => {
      const expanded = mobileToggle.getAttribute("aria-expanded") === "true";
      mobileToggle.setAttribute("aria-expanded", String(!expanded));
      mobileDrawer.classList.toggle("open", !expanded);
      mobileDrawer.setAttribute("aria-hidden", String(expanded));
    });

    mobileDrawer.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        mobileToggle.setAttribute("aria-expanded", "false");
        mobileDrawer.classList.remove("open");
        mobileDrawer.setAttribute("aria-hidden", "true");
      });
    });
  }

  // 3. Active Section Highlighting
  const sections = document.querySelectorAll("main section[id]");
  const navObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const id = entry.target.getAttribute("id");
        navLinks.forEach((link) => {
          link.classList.toggle("active", link.getAttribute("href") === `#${id}`);
        });
      });
    },
    { rootMargin: "-35% 0px -55% 0px" }
  );
  sections.forEach((sec) => navObserver.observe(sec));

  // 4. Reveal Animations on Scroll
  const revealEls = document.querySelectorAll(".reveal-up, .reveal-fade");
  const revealObserver = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in-view");
          obs.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.1 }
  );
  revealEls.forEach((el) => revealObserver.observe(el));

  // 5. Portfolio Tab Switching + Category Card Jump
  function activateTab(tabId) {
    tabBtns.forEach((btn) => {
      const isMatch = btn.dataset.tab === tabId;
      btn.classList.toggle("active", isMatch);
      btn.setAttribute("aria-selected", String(isMatch));
    });

    tabPanels.forEach((panel) => {
      const isMatch = panel.id === `panel-${tabId}`;
      panel.classList.toggle("active", isMatch);
      panel.hidden = !isMatch;
    });

    if (externalSampleLink && window.PUGAL_SAMPLE_LINKS && window.PUGAL_SAMPLE_LINKS[tabId]) {
      externalSampleLink.href = window.PUGAL_SAMPLE_LINKS[tabId];
    }
  }

  tabBtns.forEach((btn) => {
    btn.addEventListener("click", () => activateTab(btn.dataset.tab));
  });

  document.querySelectorAll("[data-category-jump]").forEach((trigger) => {
    trigger.addEventListener("click", (e) => {
      e.preventDefault();
      const targetTab = trigger.dataset.categoryJump;
      activateTab(targetTab);
      const workSection = document.getElementById("our-work");
      if (workSection) {
        workSection.scrollIntoView({ behavior: "smooth" });
      }
    });
  });

  // 6. Load More Original Photos via Flask API
  document.querySelectorAll(".load-more-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const category = btn.dataset.category;
      const offset = parseInt(btn.dataset.offset || "12", 10);
      const originalText = btn.textContent;
      btn.disabled = true;
      btn.textContent = "Loading Original Photos...";

      try {
        const res = await fetch(`/api/gallery/${category}?offset=${offset}&limit=12`);
        if (!res.ok) throw new Error("Failed to load gallery");
        const data = await res.json();
        const grid = document.getElementById(`grid-${category}`);
        const tagLabel = category === "traditional" ? "Traditional" : "Candid";

        data.items.forEach((photo) => {
          const fig = document.createElement("figure");
          fig.className = "gallery-item";
          const imgUrl = `/static/${photo.src}`;
          fig.dataset.lightboxSrc = imgUrl;
          fig.dataset.lightboxAlt = photo.alt;
          fig.dataset.category = category;
          fig.innerHTML = `
            <img src="${imgUrl}" alt="${photo.alt}" loading="lazy" />
            <figcaption class="gallery-overlay">
              <span class="gallery-tag">${tagLabel}</span>
              <span class="gallery-zoom-icon" aria-hidden="true">&#x2922;</span>
            </figcaption>
          `;
          grid.appendChild(fig);
        });

        const nextOffset = offset + data.items.length;
        if (data.has_more) {
          btn.dataset.offset = String(nextOffset);
          btn.disabled = false;
          btn.textContent = `Load More ${tagLabel} Photos (${data.total - nextOffset} remaining)`;
        } else {
          btn.parentElement.remove();
        }
      } catch (err) {
        btn.disabled = false;
        btn.textContent = originalText;
      }
    });
  });

  // 7. Full-Screen Photo Lightbox (Event Delegation)
  const lightboxModal = document.getElementById("lightboxModal");
  const lightboxImage = document.getElementById("lightboxImage");
  const lightboxCaption = document.getElementById("lightboxCaption");
  const lightboxClose = document.getElementById("lightboxClose");
  const lightboxPrev = document.getElementById("lightboxPrev");
  const lightboxNext = document.getElementById("lightboxNext");

  let lightboxItems = [];
  let lightboxIndex = 0;

  function showLightboxAt(index) {
    if (!lightboxItems.length) return;
    lightboxIndex = (index + lightboxItems.length) % lightboxItems.length;
    const item = lightboxItems[lightboxIndex];
    lightboxImage.src = item.src;
    lightboxImage.alt = item.alt;
    lightboxCaption.textContent = `${item.alt} (${lightboxIndex + 1} / ${lightboxItems.length})`;
    lightboxModal.hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closeLightbox() {
    lightboxModal.hidden = true;
    lightboxImage.src = "";
    document.body.style.overflow = "";
  }

  document.addEventListener("click", (e) => {
    const galleryCard = e.target.closest(".gallery-item");
    if (galleryCard) {
      const cat = galleryCard.dataset.category;
      const allInCat = Array.from(document.querySelectorAll(`.gallery-item[data-category="${cat}"]`));
      lightboxItems = allInCat.map((el) => ({
        src: el.dataset.lightboxSrc,
        alt: el.dataset.lightboxAlt,
      }));
      const clickedIndex = allInCat.indexOf(galleryCard);
      showLightboxAt(Math.max(0, clickedIndex));
    }
  });

  if (lightboxClose) lightboxClose.addEventListener("click", closeLightbox);
  if (lightboxPrev) lightboxPrev.addEventListener("click", () => showLightboxAt(lightboxIndex - 1));
  if (lightboxNext) lightboxNext.addEventListener("click", () => showLightboxAt(lightboxIndex + 1));
  if (lightboxModal) {
    lightboxModal.addEventListener("click", (e) => {
      if (e.target === lightboxModal) closeLightbox();
    });
  }

  // 8. Wedding Films & Album PDF Preview Modal
  const mediaModal = document.getElementById("mediaModal");
  const mediaModalTitle = document.getElementById("mediaModalTitle");
  const mediaModalFrame = document.getElementById("mediaModalFrame");
  const mediaModalClose = document.getElementById("mediaModalClose");

  function openMediaModal(url, title) {
    mediaModalTitle.textContent = title || "Pugal Studio Showcase";
    mediaModalFrame.src = url;
    mediaModal.hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closeMediaModal() {
    mediaModal.hidden = true;
    mediaModalFrame.src = "";
    document.body.style.overflow = "";
  }

  document.addEventListener("click", (e) => {
    const videoTrigger = e.target.closest("[data-video-embed]");
    if (videoTrigger) {
      openMediaModal(videoTrigger.dataset.videoEmbed, videoTrigger.dataset.videoTitle);
      return;
    }

    const albumTrigger = e.target.closest("[data-album-preview]");
    if (albumTrigger) {
      openMediaModal(albumTrigger.dataset.albumPreview, albumTrigger.dataset.albumTitle);
    }
  });

  if (mediaModalClose) mediaModalClose.addEventListener("click", closeMediaModal);
  if (mediaModal) {
    mediaModal.addEventListener("click", (e) => {
      if (e.target === mediaModal) closeMediaModal();
    });
  }

  document.addEventListener("keydown", (e) => {
    if (!lightboxModal.hidden) {
      if (e.key === "Escape") closeLightbox();
      if (e.key === "ArrowLeft") showLightboxAt(lightboxIndex - 1);
      if (e.key === "ArrowRight") showLightboxAt(lightboxIndex + 1);
    } else if (!mediaModal.hidden && e.key === "Escape") {
      closeMediaModal();
    }
  });

  // 9. Package Selection Pre-Fill
  const packageSelect = document.getElementById("enqPackage");
  const nameInput = document.getElementById("enqName");

  document.querySelectorAll(".select-package-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const choice = btn.dataset.packageChoice;
      if (packageSelect) {
        const match = Array.from(packageSelect.options).find((opt) => opt.value === choice);
        if (match) packageSelect.value = choice;
      }
      const contactSection = document.getElementById("contact");
      if (contactSection) {
        contactSection.scrollIntoView({ behavior: "smooth" });
      }
      setTimeout(() => {
        if (nameInput) nameInput.focus({ preventScroll: true });
      }, 500);
    });
  });
  // 10. Enquiry Form Submission
  const enquiryForm = document.getElementById("enquiryForm");
  const formFeedback = document.getElementById("formFeedback");
  const submitBtn = document.getElementById("submitEnquiryBtn");

  if (enquiryForm) {
    enquiryForm.addEventListener("submit", async (e) => {
      e.preventDefault();

      if (submitBtn.disabled) return;

      formFeedback.hidden = true;
      formFeedback.className = "form-feedback";

      const payload = {
        name: document.getElementById("enqName").value.trim(),
        phone: document.getElementById("enqPhone").value.trim(),
        event_date: document.getElementById("enqDate").value,
        location: document.getElementById("enqLocation").value.trim(),
        package: document.getElementById("enqPackage").value,
        message: document.getElementById("enqMessage").value.trim(),
      };

      const whatsappMessage = [
        "New Wedding Enquiry - Pugal Studio",
        "",
        `Name: ${payload.name}`,
        `Phone: ${payload.phone}`,
        `Event Date: ${payload.event_date}`,
        `Location: ${payload.location}`,
        `Package: ${payload.package}`,
        `Message: ${payload.message}`,
        "",
        "Please contact the customer. Thank you!"
      ].join("\n");

      const whatsappURL =
        `https://wa.me/918526819404?text=${encodeURIComponent(whatsappMessage)}`;

      // Open a blank tab during the customer's submit click
      const whatsappWindow = window.open("about:blank", "_blank");

      submitBtn.disabled = true;
      submitBtn.textContent = "SENDING ENQUIRY...";

      try {
        const res = await fetch("/api/enquire", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });

        const data = await res.json();

        if (!res.ok || !data.ok) {
          throw new Error(
            data.error || "Please check your details and try again."
          );
        }

        formFeedback.textContent = data.message;
        formFeedback.classList.add("success");
        formFeedback.hidden = false;

        enquiryForm.reset();

        if (whatsappWindow && !whatsappWindow.closed) {
          whatsappWindow.location.href = whatsappURL;
        } else {
          formFeedback.textContent =
            "Enquiry saved! Browser blocked WhatsApp opening. Please allow pop-ups.";
        }

      } catch (err) {
        if (whatsappWindow && !whatsappWindow.closed) {
          whatsappWindow.close();
        }

        formFeedback.textContent = err.message;
        formFeedback.classList.add("error");
        formFeedback.hidden = false;

      } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = "SUBMIT ENQUIRY";
      }
    });
  }
});
