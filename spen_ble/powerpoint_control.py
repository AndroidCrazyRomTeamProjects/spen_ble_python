
class PowerPointController:
    def __init__(self):
        self.view = None
        self._loaded = False

    def _ensure_loaded(self):
        if self._loaded:
            return
        try:
            import win32com.client
            self.app = win32com.client.Dispatch("PowerPoint.Application")

            # Make sure PowerPoint is visible
            self.app.Visible = True

            # If no slideshow is running, start it automatically
            if self.app.SlideShowWindows.Count == 0:
                pres = self.app.ActivePresentation
                pres.SlideShowSettings.Run()

            # Attach to the slideshow window
            self.view = self.app.SlideShowWindows(1).View
            self._loaded = True
        except Exception as e:
            print("[PPT ERROR] Cannot attach to PowerPoint:", e)
            self.view = None
            self._loaded = True

    def next(self):
        self._ensure_loaded()
        if self.view:
            try:
                self.view.Next()
                return True
            except Exception:
                return False
        return False

    def previous(self):
        self._ensure_loaded()
        if self.view:
            try:
                self.view.Previous()
                return True
            except Exception:
                return False
        return False
