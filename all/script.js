gsap.registerPlugin(ScrollTrigger);

gsap.to(".fade-in", {
  scrollTrigger: {
    trigger: ".fade-in",
    start: "top 80%",
    toggleActions: "play none none none"
  },
  opacity: 1,
  y: 0,
  duration: 1.2,
  ease: "power3.out"
});
