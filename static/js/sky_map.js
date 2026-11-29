const target = document.querySelector("#target").value.trim();
const query = new URLSearchParams({ target });

A.init.then(() => {
    const aladin = A.aladin("#aladin-lite-div", {
        survey: "https://skies.esac.esa.int/DSSColor",
        fov: 30,
        target
    });

    return fetch(`/sky_map?${query}`)
        .then(response => {
            if (!response.ok) {
                throw new Error(`Sky-map request failed: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            document.getElementById("object-name").textContent =
                data.name || "Unavailable";
            document.getElementById("object-category").textContent =
                "Category: " + (data.category || "Unavailable");
            document.getElementById("object-ra").textContent =
                "Right Ascension: " + (data.ra ?? "Unavailable");
            document.getElementById("object-dec").textContent =
                "Declination: " + (data.dec ?? "Unavailable");
            document.getElementById("object-distance").textContent =
                "Distance: " + (data.distance ?? "Unavailable");
            document.getElementById("object-constellation").textContent =
                "Constellation: " + (data.constellation || "Unavailable");

            const raDegrees = Number.parseFloat(data.ra);
            const decDegrees = Number.parseFloat(data.dec);

            if (!Number.isFinite(raDegrees) || !Number.isFinite(decDegrees)) {
                throw new Error(`No valid coordinates found for "${target}".`);
            }

            aladin.gotoRaDec(raDegrees, decDegrees);
        });
}).catch(error => {
    console.error("Could not display the requested sky object:", error);
});