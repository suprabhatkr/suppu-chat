from textual.widgets import Input

class SpaceInput(Input):
    """Input that correctly handles spacebar."""
    
    def _on_key(self, event) -> None:
        if event.key == "space":
            event.stop()          # stop it being swallowed by parent
            self.insert_text_at_cursor(" ")