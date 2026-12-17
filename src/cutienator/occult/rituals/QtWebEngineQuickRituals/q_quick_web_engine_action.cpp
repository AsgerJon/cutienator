//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineAction in
//  QtWebEngineQuick/private/qquickwebengineaction_p.h. Its objects are Qt's,
//  and a QQuickWebEngineView hands them out: an eldritch class. What it has
//  is read, set and called by the names its meta object gives, so nothing
//  here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  QString QQuickWebEngineAction::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_action_text(const QObject *self) {
  return new QString(self->property("text").value<QString>());
}

//  QString QQuickWebEngineAction::iconName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_action_icon_name(const QObject *self) {
  return new QString(self->property("iconName").value<QString>());
}

//  bool QQuickWebEngineAction::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_action_is_enabled(const QObject *self) {
  return self->property("enabled").toBool();
}

//  void QQuickWebEngineAction::trigger()
extern "C" Q_DECL_EXPORT
void ritual_cute_web_action_trigger(QObject *self) {
  QMetaObject::invokeMethod(
      self, "trigger", Qt::DirectConnection);
}
