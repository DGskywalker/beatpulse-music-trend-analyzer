document.addEventListener("DOMContentLoaded", () => {
    
    // --- Local Database for Blockbusters Override ---
    const LOCAL_BLOCKBUSTERS = {
        song: [
            {
                title: "Hate That I Made You Love Me",
                artist: "Ariana Grande",
                genre: "Pop",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/56/f4/96/56f49612-02dd-83f4-44fe-d2118cc70707/26UMGIM51129.rgb.jpg/500x500bb.jpg",
                danceability: 0.70,
                energy: 0.65,
                loudness: -5.5,
                tempo: 115,
                valence: 0.55,
                acousticness: 0.12,
                playlist_present: true
            },
            {
                title: "Choosin' Texas",
                artist: "Ella Langley",
                genre: "Pop",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/e2/91/4d/e2914d0a-7f1d-f04c-fbf4-c50b38548838/196873638690.jpg/500x500bb.jpg",
                danceability: 0.58,
                energy: 0.72,
                loudness: -4.8,
                tempo: 134,
                valence: 0.60,
                acousticness: 0.18,
                playlist_present: true
            },
            {
                title: "Janice STFU",
                artist: "Drake",
                genre: "Hip Hop",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/7f/39/61/7f396123-be56-bc11-eaab-976441808e58/26UMGIM63622.rgb.jpg/500x500bb.jpg",
                danceability: 0.82,
                energy: 0.58,
                loudness: -6.2,
                tempo: 98,
                valence: 0.45,
                acousticness: 0.08,
                playlist_present: true
            },
            {
                title: "Be Her",
                artist: "Ella Langley",
                genre: "Pop",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/a1/ba/64/a1ba6484-f462-1b88-ddff-d4c014d5f265/196874018361.jpg/500x500bb.jpg",
                danceability: 0.60,
                energy: 0.70,
                loudness: -5.0,
                tempo: 126,
                valence: 0.52,
                acousticness: 0.15,
                playlist_present: true
            },
            {
                title: "I Just Might",
                artist: "Bruno Mars",
                genre: "Pop",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/ed/46/bf/ed46bf4e-7cb9-965a-54f3-03059977fe6c/075679589293.jpg/500x500bb.jpg",
                danceability: 0.76,
                energy: 0.75,
                loudness: -4.5,
                tempo: 118,
                valence: 0.78,
                acousticness: 0.05,
                playlist_present: true
            },
            {
                title: "Man I Need",
                artist: "Olivia Dean",
                genre: "R&B",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/08/e2/21/08e22164-7c0b-1522-818f-e0e74f62dc49/25UMGIM69703.rgb.jpg/500x500bb.jpg",
                danceability: 0.68,
                energy: 0.60,
                loudness: -6.0,
                tempo: 105,
                valence: 0.58,
                acousticness: 0.22,
                playlist_present: true
            },
            {
                title: "So Easy (To Fall In Love)",
                artist: "Olivia Dean",
                genre: "R&B",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/08/e2/21/08e22164-7c0b-1522-818f-e0e74f62dc49/25UMGIM69703.rgb.jpg/500x500bb.jpg",
                danceability: 0.70,
                energy: 0.55,
                loudness: -6.5,
                tempo: 94,
                valence: 0.65,
                acousticness: 0.35,
                playlist_present: true
            },
            {
                title: "Shabang",
                artist: "Drake",
                genre: "Hip Hop",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/7f/39/61/7f396123-be56-bc11-eaab-976441808e58/26UMGIM63622.rgb.jpg/500x500bb.jpg",
                danceability: 0.85,
                energy: 0.62,
                loudness: -5.8,
                tempo: 138,
                valence: 0.40,
                acousticness: 0.05,
                playlist_present: true
            },
            {
                title: "I Can't Love You Anymore",
                artist: "Ella Langley",
                genre: "Pop",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/26/35/03/26350323-d656-4817-49e6-4d658af8363a/196874332917.jpg/500x500bb.jpg",
                danceability: 0.55,
                energy: 0.68,
                loudness: -5.2,
                tempo: 120,
                valence: 0.48,
                acousticness: 0.25,
                playlist_present: true
            },
            {
                title: "Dracula",
                artist: "Tame Impala",
                genre: "EDM",
                year: 2026,
                duration_ms: 200000,
                artwork_url: "https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/36/be/b4/36beb41f-c644-55cb-9fbb-bf0622a66653/196873644783.jpg/500x500bb.jpg",
                danceability: 0.74,
                energy: 0.80,
                loudness: -4.2,
                tempo: 124,
                valence: 0.68,
                acousticness: 0.02,
                playlist_present: true
            }
        ]
    };

    // --- Tab Switching ---
    const navLinks = document.querySelectorAll(".nav-link, .search-nav-btn");
    const tabContents = document.querySelectorAll(".tab-content");

    navLinks.forEach(link => {
        link.addEventListener("click", () => {
            const targetTab = link.getAttribute("data-tab");
            
            navLinks.forEach(l => l.classList.remove("active"));
            tabContents.forEach(c => c.classList.remove("active"));
            
            // Set matching header links active
            const matchedLink = document.querySelector(`.nav-link[data-tab="${targetTab}"]`);
            if (matchedLink) matchedLink.classList.add("active");
            
            const targetEl = document.getElementById(targetTab);
            if (targetEl) targetEl.classList.add("active");
        });
    });

    // Logo click refreshes Home
    const logoRefresh = document.getElementById("logo-refresh");
    if (logoRefresh) {
        logoRefresh.addEventListener("click", () => {
            navLinks.forEach(l => l.classList.remove("active"));
            tabContents.forEach(c => c.classList.remove("active"));
            document.querySelector('.nav-link[data-tab="home-tab"]').classList.add("active");
            document.getElementById("home-tab").classList.add("active");
        });
    }

    // Hero Play button action
    const heroPredictBtn = document.getElementById("hero-action-predict");
    if (heroPredictBtn) {
        heroPredictBtn.addEventListener("click", () => {
            // Predict Ariana Grande song
            const arianaData = LOCAL_BLOCKBUSTERS.song.find(s => s.title === "Hate That I Made You Love Me");
            if (arianaData) {
                openDetailModal(arianaData, "song");
            }
        });
    }

    const heroVerifyBtn = document.getElementById("hero-action-verify");
    if (heroVerifyBtn) {
        heroVerifyBtn.addEventListener("click", () => {
            document.querySelector('.nav-link[data-tab="verify-tab"]').click();
        });
    }

    // --- Dynamic Content Initial Ingestion ---
    async function loadDashboardAndTop10() {
        try {
            // 1. Fetch Trending Projections (Home Rows)
            const songsResponse = await fetch("/api/predictions/trending-songs");
            const songs = await songsResponse.json();
            renderHomeSongs(songs);

            // 2. Render Global Top 10 Shelves
            renderTop10Songs(songs);
        } catch (err) {
            console.error("Error loading dashboard data:", err);
        }
    }

    function renderHomeSongs(songs) {
        const scroller = document.getElementById("trending-songs-scroller");
        if (!scroller) return;
        scroller.innerHTML = "";
        
        songs.forEach(song => {
            const card = document.createElement("div");
            card.className = "netflix-card";
            
            // Try to find matching artwork in local blockbuster database
            const localData = LOCAL_BLOCKBUSTERS.song.find(s => s.title.toLowerCase() === song.title.toLowerCase());
            const posterUrl = localData ? localData.artwork_url : "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?q=80&w=300&auto=format&fit=crop";
            
            card.innerHTML = `
                <div class="card-poster" style="background-image: url('${posterUrl}')">
                    <div class="card-verif-badge success"><i class="fa-solid fa-circle-check"></i> ${song.trend_score.toFixed(0)}% Trend</div>
                </div>
                <div class="card-details">
                    <div class="card-title">${song.title}</div>
                    <div class="card-meta">${song.artist}</div>
                    <div class="card-metric-row">
                        <span class="card-metric-label">Popularity</span>
                        <span class="card-metric-val success">${song.popularity.toFixed(0)}</span>
                    </div>
                </div>
            `;
            
            card.addEventListener("click", () => {
                const modalData = localData ? localData : {
                    title: song.title,
                    artist: song.artist,
                    genre: "Pop",
                    year: 2024,
                    duration_ms: 180000,
                    artwork_url: posterUrl
                };
                openDetailModal(modalData, "song");
            });
            scroller.appendChild(card);
        });
    }



    function renderTop10Songs(songs) {
        const row = document.getElementById("top10-songs-row");
        if (!row) return;
        row.innerHTML = "";
        
        // Sort songs by hit probability, slice top 10
        const sorted = songs.sort((a,b) => b.hit_probability - a.hit_probability).slice(0, 10);
        
        sorted.forEach((song, idx) => {
            const localData = LOCAL_BLOCKBUSTERS.song.find(s => s.title.toLowerCase() === song.title.toLowerCase());
            const posterUrl = localData ? localData.artwork_url : "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?q=80&w=300&auto=format&fit=crop";
            
            const wrapper = document.createElement("div");
            wrapper.className = "top10-card-wrapper";
            
            wrapper.innerHTML = `
                <div class="top10-rank-number">${idx + 1}</div>
                <div class="netflix-card">
                    <div class="card-poster" style="background-image: url('${posterUrl}')">
                        <div class="card-verif-badge success"><i class="fa-solid fa-star"></i> Rank #${idx + 1}</div>
                    </div>
                    <div class="card-details">
                        <div class="card-title">${song.title}</div>
                        <div class="card-meta">${song.artist}</div>
                        <div class="card-metric-row">
                            <span class="card-metric-label">Popularity</span>
                            <span class="card-metric-val success">${song.popularity.toFixed(0)}</span>
                        </div>
                    </div>
                </div>
            `;
            
            wrapper.querySelector(".netflix-card").addEventListener("click", () => {
                const modalData = localData ? localData : {
                    title: song.title,
                    artist: song.artist,
                    genre: "Pop",
                    year: 2024,
                    duration_ms: 180000,
                    artwork_url: posterUrl
                };
                openDetailModal(modalData, "song");
            });
            
            row.appendChild(wrapper);
        });
    }



    // --- Search Tab Functionality ---
    const searchInput = document.getElementById("live-search-input");
    const searchClearBtn = document.getElementById("search-clear-btn");
    const searchResultsGrid = document.getElementById("search-results-grid");
    const resultsCountText = document.getElementById("results-count-text");
    const manualFallbackBox = document.getElementById("manual-fallback-box");
    const manualDraftBtn = document.getElementById("manual-draft-btn");
    
    let searchType = "song"; // default
    let searchTimeout = null;


    if (searchInput) {
        searchInput.addEventListener("input", (e) => {
            const query = e.target.value.trim();
            if (query.length > 0) {
                searchClearBtn.style.display = "block";
            } else {
                searchClearBtn.style.display = "none";
            }
            
            // Debounce search input for 350ms
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                triggerSearch();
            }, 350);
        });
    }

    if (searchClearBtn) {
        searchClearBtn.addEventListener("click", () => {
            searchInput.value = "";
            searchClearBtn.style.display = "none";
            triggerSearch();
        });
    }

    if (manualDraftBtn) {
        manualDraftBtn.addEventListener("click", () => {
            const queryVal = searchInput.value.trim();
            const placeholderData = {
                title: queryVal || "Custom Song Draft",
                artist: "Custom Artist",
                genre: "Pop",
                year: 2024,
                duration_ms: 180000,
                artwork_url: "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?q=80&w=300&auto=format&fit=crop"
            };
            openDetailModal(placeholderData, "song", true); // true indicates a custom draft
        });
    }

    async function triggerSearch() {
        const query = searchInput.value.trim();
        if (!query) {
            searchResultsGrid.innerHTML = `
                <div class="search-placeholder">
                    <i class="fa-solid fa-globe placeholder-globe-icon"></i>
                    <p>Type above to query the internet and verify catalog metadata instantly.</p>
                </div>
            `;
            resultsCountText.textContent = "Awaiting search query...";
            manualFallbackBox.classList.add("hidden");
            return;
        }

        searchResultsGrid.innerHTML = `
            <div class="search-placeholder">
                <i class="fa-solid fa-spinner fa-spin placeholder-globe-icon"></i>
                <p>Searching iTunes global servers...</p>
            </div>
        `;
        resultsCountText.textContent = `Searching for "${query}"...`;

        try {
            const matchingLocal = LOCAL_BLOCKBUSTERS.song.filter(item => 
                item.title.toLowerCase().includes(query.toLowerCase()) ||
                item.artist.toLowerCase().includes(query.toLowerCase())
            );

            // Fetch from internet search endpoint
            const res = await fetch(`/api/search?q=${encodeURIComponent(query)}`);
            const data = await res.json();
            
            // Merge results, prioritizing local database blockbusters to ensure high-fidelity covers/ratings
            const combinedResults = [...matchingLocal];
            data.forEach(item => {
                // Check if already in combined
                const duplicate = combinedResults.find(c => c.title.toLowerCase() === item.title.toLowerCase() && c.artist.toLowerCase() === item.artist.toLowerCase());
                if (!duplicate) {
                    // Convert artwork to high res 500x500bb
                    const hiRes = item.artwork_url ? item.artwork_url.replace("100x100bb.jpg", "500x500bb.jpg") : "";
                    combinedResults.push({
                        title: item.title,
                        artist: item.artist,
                        genre: item.genre,
                        year: item.year,
                        duration_ms: item.duration_ms,
                        artwork_url: hiRes || "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?q=80&w=300&auto=format&fit=crop"
                    });
                }
            });

            renderSearchResults(combinedResults);
        } catch (err) {
            console.error("Search failed:", err);
            searchResultsGrid.innerHTML = `
                <div class="search-placeholder">
                    <i class="fa-solid fa-triangle-exclamation placeholder-globe-icon text-neon-red"></i>
                    <p>Failed to retrieve verification records. Check local connection status.</p>
                </div>
            `;
            resultsCountText.textContent = "Error querying records.";
        }
    }

    function renderSearchResults(results) {
        searchResultsGrid.innerHTML = "";
        
        if (results.length === 0) {
            searchResultsGrid.innerHTML = `
                <div class="search-placeholder">
                    <i class="fa-solid fa-face-frown placeholder-globe-icon"></i>
                    <p>No verified entries match this query. You can click below to analyze it as a custom draft.</p>
                </div>
            `;
            resultsCountText.textContent = "0 Verified Entries Found";
            manualFallbackBox.classList.remove("hidden");
            return;
        }

        resultsCountText.textContent = `${results.length} Verified Entries Found`;
        manualFallbackBox.classList.remove("hidden");

        results.forEach(item => {
            const card = document.createElement("div");
            card.className = "netflix-card";
            
            card.innerHTML = `
                <div class="card-poster" style="background-image: url('${item.artwork_url}')">
                    <div class="card-verif-badge success"><i class="fa-solid fa-circle-check"></i> Verified</div>
                </div>
                <div class="card-details">
                    <div class="card-title">${item.title}</div>
                    <div class="card-meta">${item.artist}</div>
                    <div class="card-metric-row">
                        <span class="card-metric-label">Genre</span>
                        <span class="card-metric-val">${item.genre}</span>
                    </div>
                </div>
            `;

            card.addEventListener("click", () => {
                openDetailModal(item, searchType);
            });

            searchResultsGrid.appendChild(card);
        });
    }

    // --- Detail Modal Overlay & Prediction Logic ---
    const detailModal = document.getElementById("detail-modal");
    const modalCloseBtn = document.getElementById("modal-close-btn");
    const slidersContainer = document.getElementById("modal-sliders-container");
    const probPercentage = document.getElementById("prob-percentage");
    const probRing = document.getElementById("prob-ring");
    const outcomeStatusBadge = document.getElementById("outcome-status-badge");
    const outcomeStatusIcon = document.getElementById("outcome-status-icon");
    const outcomeStatusText = document.getElementById("outcome-status-text");
    const secMetricLabel = document.getElementById("sec-metric-label");
    const secMetricValue = document.getElementById("sec-metric-value");
    const secMetricUnit = document.getElementById("sec-metric-unit");

    let activeModalItem = null;
    let activeModalType = null;
    let modalRadarChart = null;
    let recalculateTimeout = null;

    if (modalCloseBtn) {
        modalCloseBtn.addEventListener("click", () => {
            detailModal.classList.add("hidden");
            if (modalRadarChart) {
                modalRadarChart.destroy();
                modalRadarChart = null;
            }
        });
    }

    // Close on clicking overlay background
    if (detailModal) {
        detailModal.addEventListener("click", (e) => {
            if (e.target === detailModal) {
                modalCloseBtn.click();
            }
        });
    }

    function formatDuration(ms) {
        const totalSecs = Math.floor(ms / 1000);
        const mins = Math.floor(totalSecs / 60);
        const secs = totalSecs % 60;
        return `${mins}:${secs.toString().padStart(2, '0')}`;
    }

    function openDetailModal(item, type, isCustomDraft = false) {
        activeModalItem = item;
        activeModalType = type;

        // Set basic metadata
        document.getElementById("modal-item-title").textContent = item.title;
        document.getElementById("modal-item-artist").textContent = item.artist;
        document.getElementById("modal-meta-genre").textContent = item.genre;
        document.getElementById("modal-meta-year").textContent = item.year;
        
        const durationFormatted = type === "song" ? formatDuration(item.duration_ms) : `${Math.round(item.duration_ms / 60000)}m`;
        document.getElementById("modal-meta-duration").textContent = durationFormatted;

        // Set banner background
        const bannerBg = document.getElementById("modal-banner-bg");
        if (bannerBg) {
            bannerBg.style.backgroundImage = `linear-gradient(to top, #181818 15%, rgba(24,24,24,0.3) 100%), url('${item.artwork_url}')`;
        }

        // Set verification badge
        const badge = document.getElementById("modal-verif-badge");
        if (isCustomDraft) {
            badge.className = "modal-verification-badge";
            badge.style.color = "var(--warning-orange)";
            badge.style.borderColor = "var(--warning-orange)";
            badge.style.background = "rgba(255,164,0,0.12)";
            badge.innerHTML = `<i class="fa-solid fa-pen-nib"></i> CUSTOM DESIGN DRAFT`;
        } else {
            badge.className = "modal-verification-badge";
            badge.style.color = "var(--success-green)";
            badge.style.borderColor = "var(--success-green)";
            badge.style.background = "rgba(70,211,105,0.12)";
            badge.innerHTML = `<i class="fa-solid fa-circle-check"></i> VERIFIED FROM INTERNET`;
        }

        // Render Adjustment Sliders in Left Column
        renderSliders(item, type);

        // Open modal view
        detailModal.classList.remove("hidden");

        // Run initial model prediction calculation
        calculatePredictions();
    }

    function renderSliders(item, type) {
        slidersContainer.innerHTML = "";
        
        // Song Audio Sliders (pre-filled with local database features or defaults)
        const songParams = [
            { label: "Danceability", id: "slide-danceability", min: 0, max: 1, step: 0.01, val: item.danceability ?? 0.55 },
            { label: "Energy", id: "slide-energy", min: 0, max: 1, step: 0.01, val: item.energy ?? 0.50 },
            { label: "Tempo (BPM)", id: "slide-tempo", min: 50, max: 200, step: 1, val: item.tempo ?? 100 },
            { label: "Loudness (dB)", id: "slide-loudness", min: -60, max: 0, step: 0.1, val: item.loudness ?? -9.0 },
            { label: "Valence (Positivity)", id: "slide-valence", min: 0, max: 1, step: 0.01, val: item.valence ?? 0.40 },
            { label: "Acousticness", id: "slide-acousticness", min: 0, max: 1, step: 0.01, val: item.acousticness ?? 0.30 }
        ];

        songParams.forEach(p => {
            const grp = document.createElement("div");
            grp.className = "form-slider-group";
            grp.innerHTML = `
                <div class="slider-label-row">
                    <span>${p.label}</span>
                    <span class="slider-val-num" id="${p.id}-val">${p.val.toFixed(p.id.includes('tempo') ? 0 : 2)}</span>
                </div>
                <input type="range" id="${p.id}" min="${p.min}" max="${p.max}" step="${p.step}" value="${p.val}">
            `;

            const sliderEl = grp.querySelector("input");
            sliderEl.addEventListener("input", (e) => {
                document.getElementById(`${p.id}-val`).textContent = parseFloat(e.target.value).toFixed(p.id.includes('tempo') ? 0 : 2);
                debouncedRecalculate();
            });

            slidersContainer.appendChild(grp);
        });
    }

    function debouncedRecalculate() {
        clearTimeout(recalculateTimeout);
        recalculateTimeout = setTimeout(() => {
            calculatePredictions();
        }, 300);
    }

    async function calculatePredictions() {
        if (!activeModalItem || !activeModalType) return;
        
        // Show subtle loading inside circular percentage
        probPercentage.textContent = "...";
        
        try {
            const payload = {
                track_name: activeModalItem.title,
                artist_name: activeModalItem.artist,
                genre: activeModalItem.genre,
                danceability: parseFloat(document.getElementById("slide-danceability").value),
                energy: parseFloat(document.getElementById("slide-energy").value),
                tempo: parseFloat(document.getElementById("slide-tempo").value),
                loudness: parseFloat(document.getElementById("slide-loudness").value),
                valence: parseFloat(document.getElementById("slide-valence").value),
                acousticness: parseFloat(document.getElementById("slide-acousticness").value),
                playlist_present: activeModalItem.playlist_present ?? true,
                duration_ms: activeModalItem.duration_ms
            };

            const res = await fetch("/api/predict/song", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
            const data = await res.json();
            
            updateModalPredictionUI(
                data.hit_probability * 100,
                data.is_hit,
                "PREDICTED POPULARITY",
                data.predicted_popularity,
                "/ 100",
                payload,
                data
            );
        } catch (err) {
            console.error("Recalculation error:", err);
            probPercentage.textContent = "Err";
        }
    }

    function updateModalPredictionUI(prob, isHit, secLabel, secVal, secUnit, payload, apiData) {
        // Update dial percentage
        probPercentage.textContent = `${Math.round(prob)}%`;
        
        // Update conic gradient of ring
        probRing.style.background = `conic-gradient(var(--netflix-red) ${prob * 3.6}deg, #333 0deg)`;

        // Update outcome status badge
        if (isHit) {
            outcomeStatusBadge.className = "outcome-status-badge success";
            outcomeStatusIcon.className = "fa-solid fa-circle-check";
            outcomeStatusText.textContent = "PROJECTED BREAKOUT HIT";
        } else {
            outcomeStatusBadge.className = "outcome-status-badge danger";
            outcomeStatusIcon.className = "fa-solid fa-circle-xmark";
            outcomeStatusText.textContent = "CLASSIFIED AS UNDERPERFORMER";
        }

        // Secondary metric card
        secMetricLabel.textContent = secLabel;
        secMetricValue.textContent = typeof secVal === "number" ? ((secVal >= 0 && secLabel.includes("ROI") ? "+" : "") + secVal.toFixed(1)) : secVal;
        secMetricUnit.textContent = secUnit;

        // Render Factors checklist
        const listContainer = document.getElementById("modal-diagnostics-list");
        const verdictContainer = document.getElementById("modal-diagnostics-verdict");
        
        if (listContainer && verdictContainer && apiData && apiData.factors) {
            listContainer.innerHTML = "";
            
            apiData.factors.forEach(f => {
                const item = document.createElement("div");
                item.className = `diagnostics-item ${f.status === "PASS" ? "pass" : "fail"}`;
                
                const iconClass = f.status === "PASS" ? "fa-solid fa-circle-check" : "fa-solid fa-circle-xmark";
                item.innerHTML = `
                    <i class="${iconClass}"></i>
                    <span class="diagnostics-item-name">${f.name}</span>
                    <span class="diagnostics-item-detail">${f.message}</span>
                `;
                listContainer.appendChild(item);
            });
            
            // Set verdict text and style
            verdictContainer.textContent = apiData.verdict;
            verdictContainer.className = "diagnostics-verdict";
            
            if (apiData.verdict.startsWith("High")) {
                verdictContainer.classList.add("verdict-high");
            } else if (apiData.verdict.startsWith("Moderate")) {
                verdictContainer.classList.add("verdict-moderate");
            } else {
                verdictContainer.classList.add("verdict-low");
            }
        }

        // Render/update Radar Chart
        renderModalRadarChart(payload);
    }

    function renderModalRadarChart(payload) {
        const ctx = document.getElementById("modalRadarChart");
        if (!ctx) return;

        if (modalRadarChart) {
            modalRadarChart.destroy();
        }

        chartLabels = ['Danceability', 'Energy', 'Valence', 'Acousticness', 'Loudness Ratio'];
        
        // Normalize loudness ratio for radar chart (loudness range -60 to 0)
        const scaledLoudness = (payload.loudness + 60) / 60;
        
        chartData = [payload.danceability, payload.energy, payload.valence, payload.acousticness, scaledLoudness];
        hitTargetData = [0.75, 0.72, 0.60, 0.15, 0.90]; // ideal hit coordinates

        modalRadarChart = new Chart(ctx, {
            type: 'radar',
            data: {
                labels: chartLabels,
                datasets: [{
                    label: 'Current Setup',
                    data: chartData,
                    fill: true,
                    backgroundColor: 'rgba(229, 9, 20, 0.2)',
                    borderColor: 'rgb(229, 9, 20)',
                    pointBackgroundColor: 'rgb(229, 9, 20)',
                    pointBorderColor: '#fff',
                    pointHoverBackgroundColor: '#fff',
                    pointHoverBorderColor: 'rgb(229, 9, 20)'
                }, {
                    label: 'Target Hit Threshold',
                    data: hitTargetData,
                    fill: true,
                    backgroundColor: 'rgba(70, 211, 105, 0.08)',
                    borderColor: 'rgba(70, 211, 105, 0.5)',
                    pointBackgroundColor: 'rgba(70, 211, 105, 0.5)',
                    pointBorderColor: '#fff',
                    pointHoverBackgroundColor: '#fff',
                    pointHoverBorderColor: 'rgba(70, 211, 105, 0.5)'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: {
                            color: '#A3A3A3',
                            font: { family: 'Outfit', size: 9 }
                        }
                    }
                },
                scales: {
                    r: {
                        grid: { color: 'rgba(255, 255, 255, 0.05)' },
                        angleLines: { color: 'rgba(255, 255, 255, 0.05)' },
                        pointLabels: {
                            color: '#A3A3A3',
                            font: { family: 'Outfit', size: 9 }
                        },
                        ticks: { display: false, max: 1.0, min: 0.0 }
                    }
                }
            }
        });
    }

    // --- Hero Quick Song Search Check ---
    const heroSearchInput = document.getElementById("hero-search-input");
    const heroSearchBtn = document.getElementById("hero-search-btn");
    const heroSearchError = document.getElementById("hero-search-error");

    if (heroSearchBtn && heroSearchInput) {
        heroSearchBtn.addEventListener("click", () => {
            performHeroSongCheck();
        });
        
        heroSearchInput.addEventListener("keydown", (e) => {
            if (e.key === "Enter") {
                performHeroSongCheck();
            }
        });
    }

    async function performHeroSongCheck() {
        const query = heroSearchInput.value.trim();
        if (!query) return;

        heroSearchBtn.disabled = true;
        heroSearchBtn.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Checking`;
        heroSearchError.classList.add("hidden");

        try {
            // Check local blockbusters first
            let songData = LOCAL_BLOCKBUSTERS.song.find(s => s.title.toLowerCase() === query.toLowerCase());
            
            if (!songData) {
                // Fetch from backend search
                const res = await fetch(`/api/search?q=${encodeURIComponent(query)}&type=song`);
                const data = await res.json();
                
                if (data && data.length > 0) {
                    const matched = data[0]; // Take the first result
                    const hiRes = matched.artwork_url ? matched.artwork_url.replace("100x100bb.jpg", "500x500bb.jpg") : "";
                    songData = {
                        title: matched.title,
                        artist: matched.artist,
                        genre: matched.genre,
                        year: matched.year,
                        duration_ms: matched.duration_ms,
                        artwork_url: hiRes || "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?q=80&w=300&auto=format&fit=crop"
                    };
                }
            }

            if (songData) {
                // Clear input
                heroSearchInput.value = "";
                // Open prediction modal for this song
                openDetailModal(songData, "song");
            } else {
                // Show error
                heroSearchError.classList.remove("hidden");
                heroSearchError.textContent = `"${query}" could not be verified on the internet.`;
            }
        } catch (err) {
            console.error("Hero quick check failed:", err);
            heroSearchError.classList.remove("hidden");
            heroSearchError.textContent = "Connection error. Try again.";
        } finally {
            heroSearchBtn.disabled = false;
            heroSearchBtn.innerHTML = "Verify & Predict";
        }
    }

    // --- Start load ---
    loadDashboardAndTop10();
});
