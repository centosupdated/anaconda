diff -uNrp anaconda-33.16.3.5.orig/pyanaconda/ui/gui/spokes/subscription.py anaconda-33.16.3.5/pyanaconda/ui/gui/spokes/subscription.py
--- anaconda-33.16.3.5.orig/pyanaconda/ui/gui/spokes/subscription.py	2020-05-28 02:54:11.000000000 -0500
+++ anaconda-33.16.3.5/pyanaconda/ui/gui/spokes/subscription.py	2020-06-19 08:13:13.262888890 -0500
@@ -521,6 +521,10 @@ class SubscriptionSpoke(NormalSpoke):
         self._registration_error = error_message
         # also set the spoke warning banner
         self.show_warning_message(error_message)
+    
+    @property
+    def showable(self):
+        return False
 
     def initialize(self):
         NormalSpoke.initialize(self)
