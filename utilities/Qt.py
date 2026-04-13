## 'Qt' is a local module; it now uses QtPy as the binding abstraction layer.
from qtpy import QtCore, QtGui, QtWidgets

try:
	from qtpy import QtSvg
except Exception:
	QtSvg = None

try:
	from qtpy.QtWebEngineWidgets import QWebEngineView as QWebView
except Exception:
	try:
		from qtpy.QtWebKitWidgets import QWebView
	except Exception:
		QWebView = None

