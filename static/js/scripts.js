// Lucide icons
    lucide.createIcons();
    // Modal toggle
    function toggleModal() {
      const modal = document.getElementById("modal");
      modal.classList.toggle("hidden");
      modal.classList.toggle("flex");
    }
    // Sidebar
    function toggleSidebar() {
      document.getElementById("sidebar").classList.toggle("-translate-x-full");
      document.getElementById("overlay").classList.toggle("hidden");
    }
    // Collapse
    function collapseSidebar() {
      const sidebar = document.getElementById("sidebar");
      const logoText = document.getElementById("logoText");
      const menuTexts = document.querySelectorAll(".menu-text");
      const menu = document.getElementById("menu");
      sidebar.classList.toggle("w-64");
      sidebar.classList.toggle("w-20");
      logoText.classList.toggle("hidden");
      menuTexts.forEach(text => {
        text.classList.toggle("hidden");
      });
      menu.classList.toggle("items-center");
    }
    // Notifications
    function toggleNotifications() {
      document.getElementById("notificationDropdown").classList.toggle("hidden");
    }
    // User dropdown toggle
    function toggleUserMenu() {
      const menu = document.getElementById("userDropdown");
      menu.classList.toggle("hidden");
    }
    // Close dropdown when clicking outside
    document.addEventListener("click", function(e) {
      const userMenu = document.getElementById("userDropdown");
      const notifMenu = document.getElementById("notificationDropdown");
      if (!e.target.closest("#userDropdown") && !e.target.closest("[onclick='toggleUserMenu()']")) {
        userMenu.classList.add("hidden");
      }
      if (!e.target.closest("#notificationDropdown") && !e.target.closest("[onclick='toggleNotifications()']")) {
        notifMenu.classList.add("hidden");
      }
    });
    // Dark Mode
    function toggleTheme() {
      const html = document.documentElement;
      html.classList.toggle("dark");
      localStorage.setItem("theme",
        html.classList.contains("dark") ? "dark" : "light"
      );
    }

    // Load saved theme
    (function() {
      const savedTheme = localStorage.getItem("theme");
      if (savedTheme === "dark") {
        document.documentElement.classList.add("dark");
      }
    })();