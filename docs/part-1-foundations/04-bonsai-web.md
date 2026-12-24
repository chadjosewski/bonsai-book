---
search:
  exclude: true
---

**Earlier chapter numbering.** In this edition, see [7 · Bonsai Viewer and browser-based review](../v1-5-part-01/007.md).

<div class="tested-on" markdown>
**Status** Bonsai Web is announced but not released. This chapter describes the plans published on 2026-12-09 and the browser engine in the Bonsai Viewer 0.9.0post1 source. It's a preview, and it will be rewritten when the app is out.
</div>

# 4. Bonsai Web

**Bonsai Web** is the third Bonsai application ([Chapter 3](03-bonsai-viewer.md#three-applications)): an IFC viewer that runs in a web browser. This short chapter says what it's for, how it's built, where it stands and how to follow it, so you know what to expect and what to plan around.

## What it's for

Studio needs Blender and the Viewer needs installing. Many of the people who need to see a model can't or won't do either: a client on a tablet, a site manager on a phone, a planning officer, a cost consultant who only wants to check a room's area. Bonsai Web is for them. As announced on [bonsaibim.org](https://bonsaibim.org/web.html), it's meant to:

- **Open IFC models in the browser**, with nothing to install and no plug-ins, on desktops, tablets and phones.
- **Let people orbit, pan and inspect** a model: the basics of looking, not editing.
- **Share by link.** Send someone a web address and they see the model.
- **Keep the model on the reader's computer.** The page says models are read on the reader's own device, in the browser, and never uploaded.

That last point matters for professional work. Most free web viewers upload your file to someone else's server first, which is why [Chapter 8](08-first-project.md) warns against using one for a client's model. A viewer that reads the file on your own device doesn't have that problem.

## How it works

Bonsai Web is the Viewer's engine compiled for the browser. The code is in the IfcOpenShell repository beside the Viewer's, and the 0.9.0post1 source shows how the pieces fit:

- **WebAssembly.** The same C++ viewport as the desktop Viewer is compiled to WebAssembly, a format browsers run at close to native speed. That's how it can read a model on your device instead of on a server.
- **WebGPU.** It draws with WebGPU, the browser's modern graphics interface, the web counterpart of what the desktop Viewer uses. Recent versions of the major browsers support it; an older browser, or one with WebGPU switched off, won't run the viewer.
- **The Viewer's own files.** The browser engine streams the same `.ifcview` files that the desktop Viewer writes beside each IFC model ([Chapter 3](03-bonsai-viewer.md#start-a-project)), fetching only the parts it needs as you look around, from a file you pick or from a web address.
- **A browser-side cache.** A model loaded from an address can be kept in the browser's private storage, so the next visit opens it without downloading it again, and a fully cached model opens even offline.
- **Federation.** Several models can be shown together, each with its own position and name, the same ideas as a Viewer project.

So a shared link most likely points the reader's browser at model files hosted wherever you choose to put them: the viewer page fetches them straight from there and does all the work on the reader's device. How the released app will host files and build share links hasn't been documented yet, so don't plan a workflow on these details until it is.

## Status

At the time of writing:

- The app isn't released; its page says *Coming soon* and shows a still image where the live viewer will go.
- Its documentation will be at [docs.bonsaibim.org/web](https://docs.bonsaibim.org/web/) when the app arrives.
- The engine is under active development in the IfcOpenShell source, alongside the Viewer.
- Development is partly funded by donations through [Open Collective](https://opencollective.com/opensourcebim).

Until it's out, use the desktop **Viewer** for anyone who can install a program, and send a PDF of the drawings ([Part 5](../part-5-documentation/index.md)) to anyone who can't.

## How to follow it

- [bonsaibim.org/web.html](https://bonsaibim.org/web.html), the app's page, which will link the live viewer.
- The [IfcOpenShell repository](https://github.com/IfcOpenShell/IfcOpenShell) on GitHub, where the work happens in the open. The browser engine sits next to the Viewer's code.
- The [OSArch community forum](https://community.osarch.org), where releases and early builds are announced and discussed.
- [This edition](../about/edition.md) and the [Changelog](../about/changelog.md): when Bonsai Web is released, this chapter becomes a full one, like the Viewer's.

Next: [The Bonsai interface](05-interface/index.md).
