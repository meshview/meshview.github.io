      // The visitor's language: the one chosen in the menu or asked for with
      // ?lang=, which is remembered, else the first the browser asks for that
      // there is a page in. Only the addresses without a language change to it.
      (() => {
        const folders = LANGUAGES, here = CODE, root = ROOT, page = PAGE;
        const recall = () => { try { return localStorage.getItem("meshview-lang"); } catch { return null; } };
        const remember = code => { try { localStorage.setItem("meshview-lang", code); } catch { /* not kept */ } };
        const known = code => Object.hasOwn(folders, code ?? "") ? code : null;
        const base = code => known(code?.toLowerCase().split(/[-_]/)[0]);
        const asked = base(new URLSearchParams(location.search).get("lang"));
        if (asked) remember(asked);
        const wanted = asked || (here === "en"
          ? known(recall()) || (navigator.languages || []).map(base).find(Boolean) || "en"
          : here);
        if (wanted !== here) location.replace(root + folders[wanted] + page + (wanted === "en" ? "?lang=en" : "") + location.hash);
        else if (asked) history.replaceState(null, "", location.pathname + location.hash);
        addEventListener("click", event => {
          const link = event.target.closest?.(".mesh-lang-menu a");
          if (link) remember(link.hreflang);
        });
      })();
