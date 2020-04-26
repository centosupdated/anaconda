diff -uNrp anaconda-29.19.2.17.orig/pyanaconda/ui/gui/spokes/subscription.py anaconda-29.19.2.17/pyanaconda/ui/gui/spokes/subscription.py
--- anaconda-29.19.2.17.orig/pyanaconda/ui/gui/spokes/subscription.py	2020-02-20 11:12:01.000000000 -0600
+++ anaconda-29.19.2.17/pyanaconda/ui/gui/spokes/subscription.py	2020-04-25 21:33:55.603391706 -0500
@@ -103,6 +103,10 @@ class SubscriptionSpoke(NormalSpoke):
         # overridden installation source method tracking
         self._overridden_method = None
 
+    @property
+    def showable(self):
+        return False
+
     def initialize(self):
         NormalSpoke.initialize(self)
         self.initialize_start()
@@ -983,7 +987,7 @@ class SubscriptionSpoke(NormalSpoke):
         details_grid_1 = Gtk.Grid()
         details_grid_1.set_column_spacing(12)
         details_grid_1.set_row_spacing(12)
- 
+
         # first column
         service_level_label = Gtk.Label(label="<b>{}</b>".format(_("Service level")),
                                         use_markup=True, xalign=0)
