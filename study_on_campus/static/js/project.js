/* Project specific Javascript goes here. */
function toggleSidebar() {
        const sidebar = document.querySelector(".sidebar");
        const icon = document.getElementById("toggle-icon");

        sidebar.classList.toggle("collapsed");

        if (sidebar.classList.contains("collapsed")) {
          icon.classList.remove("fa-arrow-left");
          icon.classList.add("fa-arrow-right");

          // Hide all open collapses
          sidebar.querySelectorAll(".collapse.show").forEach(c => {
            new bootstrap.Collapse(c, {
              hide: true
            });
          });

          // 🔑 Remove Bootstrap collapse toggles
          sidebar.querySelectorAll(".dropdown-toggle").forEach(toggle => {
            if (toggle.hasAttribute("data-bs-toggle")) {
              toggle.setAttribute("data-bs-toggle-backup", "collapse");
              toggle.removeAttribute("data-bs-toggle");
            }
          });

        } else {
          icon.classList.remove("fa-arrow-right");
          icon.classList.add("fa-arrow-left");

          // Hide floating submenu
          document.querySelectorAll(".floating-submenu.show").forEach(menu =>
            menu.classList.remove("show")
          );

          // 🔑 Restore Bootstrap collapse toggles
          sidebar.querySelectorAll(".dropdown-toggle").forEach(toggle => {
            if (!toggle.hasAttribute("data-bs-toggle") && toggle.hasAttribute("data-bs-toggle-backup")) {
              toggle.setAttribute("data-bs-toggle", "collapse");
              toggle.removeAttribute("data-bs-toggle-backup");
            }
          });
        }
      }

      // Dropdown click handler
      document.querySelectorAll(".sidebar .dropdown-toggle").forEach(toggle => {
        toggle.addEventListener("click", function(event) {
          const sidebar = document.querySelector(".sidebar");
          const menuId = toggle.getAttribute("aria-controls");

          if (sidebar.classList.contains("collapsed")) {
            event.preventDefault();
            event.stopPropagation();

            // Build floating menu
            const submenu = document.getElementById(menuId).querySelector("ul").cloneNode(true);
            const floatingMenu = document.getElementById("floatingMenu");

            floatingMenu.querySelector("ul").innerHTML = "";
            floatingMenu.querySelector("ul").append(...submenu.children);

            // Position floating menu
            const rect = toggle.getBoundingClientRect();
            floatingMenu.style.top = rect.top + "px";
            floatingMenu.style.left = rect.right + "px";
            floatingMenu.classList.add("show");
          }
        });
      });
      document.addEventListener("click", function(event) {
        const floatingMenu = document.getElementById("floatingMenu");

        if (
          floatingMenu.classList.contains("show") &&
          !floatingMenu.contains(event.target) &&
          !event.target.classList.contains("dropdown-toggle")
        ) {
          floatingMenu.classList.remove("show");
        }
      });
