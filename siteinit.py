#! python3
"""siteinit file
"""
from mwx.plugins import frame_listview, line_profile, fft_view


def init_mainframe(self):
    """Set up the main frame.
    """
    ## Image/CCD unit length per pixel [mm/pix].
    self.graph.unit = self.output.unit = 0.05

    ## Cutoff percentile (per tail, %)
    self.graph.cutoff_threshold = self.output.cutoff_threshold = 0.05

    ## Restrict imshow sizes max <= 24e6 (bytes typ.)
    # self.graph.nbytes_threshold = self.output.nbytes_threshold = 8e6

    ## Plugins.
    self.load_plug(frame_listview)
    self.load_plug(line_profile)
    self.load_plug(fft_view)

    ## Global keymap of the main Frame.
    self.define_key('C-x o', self.load_session)
    self.define_key('C-x s', self.save_session)
    self.define_key('C-x S-s', self.save_session_as)

    @self.shellframe.define_key('S-f5')
    def exec_plugin(evt):
        self.shellframe.current_editor.buffer.exec_region()
        if hasattr(self, "Plugin"):
            self.load_plug(self.Plugin, force=1, show=1)
