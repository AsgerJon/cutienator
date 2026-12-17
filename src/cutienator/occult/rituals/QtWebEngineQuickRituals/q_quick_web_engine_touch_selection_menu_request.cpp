//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares
//  QQuickWebEngineTouchSelectionMenuRequest in
//  QtWebEngineQuick/private/qquickwebenginetouchselectionmenurequest_p.h.
//  Its objects are Qt's, and a QQuickWebEngineView hands them out: an
//  eldritch class. What it has is read, set and called by the names its meta
//  object gives, so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>

//  QRect QQuickWebEngineTouchSelectionMenuRequest::selectionBounds() const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_web_touch_menu_selection_bounds(const QObject *self) {
  return new QRect(self->property("selectionBounds").value<QRect>());
}

//  QQuickWebEngineTouchSelectionMenuRequest::TouchSelectionCommandFlags
//      touchSelectionCommandFlags() const
extern "C" Q_DECL_EXPORT
int ritual_cute_web_touch_menu_touch_selection_command_flags(
    const QObject *self) {
  //  A QFlags is the number it holds, and 'toInt' of a QVariant does
  //  not know it.
  const QVariant held = self->property("touchSelectionCommandFlags");
  return *static_cast<const int *>(held.constData());
}

//  bool QQuickWebEngineTouchSelectionMenuRequest::isAccepted() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_touch_menu_is_accepted(const QObject *self) {
  return self->property("accepted").toBool();
}

//  void QQuickWebEngineTouchSelectionMenuRequest::setAccepted(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_touch_menu_set_accepted(QObject *self, bool value) {
  self->setProperty("accepted", value);
}
