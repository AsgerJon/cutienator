//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineNewWindowRequest
//  in QtWebEngineQuick/private/qquickwebenginenewwindowrequest_p.h. Its
//  objects are Qt's, and a QQuickWebEngineView hands them out: an eldritch
//  class. What it has is read, set and called by the names its meta object
//  gives, so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qvariant.h>

//  void QQuickWebEngineNewWindowRequest::openIn(QQuickWebEngineView *view)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_new_window_open_in(QObject *self, QObject *view) {
  QMetaObject::invokeMethod(
      self, "openIn", Qt::DirectConnection,
      QGenericArgument("QQuickWebEngineView*", &view));
}
