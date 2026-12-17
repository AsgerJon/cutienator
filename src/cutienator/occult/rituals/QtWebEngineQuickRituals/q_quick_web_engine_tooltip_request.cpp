//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineTooltipRequest in
//  QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h. Its objects
//  are Qt's, and a QQuickWebEngineView hands them out: an eldritch class.
//  What it has is read, set and called by the names its meta object gives,
//  so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  int QQuickWebEngineTooltipRequest::x() const
extern "C" Q_DECL_EXPORT
int ritual_cute_web_tooltip_x(const QObject *self) {
  return self->property("x").toInt();
}

//  int QQuickWebEngineTooltipRequest::y() const
extern "C" Q_DECL_EXPORT
int ritual_cute_web_tooltip_y(const QObject *self) {
  return self->property("y").toInt();
}

//  QString QQuickWebEngineTooltipRequest::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_tooltip_text(const QObject *self) {
  return new QString(self->property("text").value<QString>());
}

//  QQuickWebEngineTooltipRequest::RequestType
//      QQuickWebEngineTooltipRequest::type() const
extern "C" Q_DECL_EXPORT
int ritual_cute_web_tooltip_type(const QObject *self) {
  return self->property("type").toInt();
}

//  bool QQuickWebEngineTooltipRequest::isAccepted() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_tooltip_is_accepted(const QObject *self) {
  return self->property("accepted").toBool();
}

//  void QQuickWebEngineTooltipRequest::setAccepted(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_tooltip_set_accepted(QObject *self, bool value) {
  self->setProperty("accepted", value);
}
