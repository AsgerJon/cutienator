//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformCursor, an eldritch class: the pointer of the mouse as Qt's
//  platform has it. Qt declares it in 'qpa/qplatformcursor.h' and hands out
//  its objects in 'QPlatformScreen::cursor()'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/qpa/qplatformcursor.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtGui/qcursor.h>
#include <QtGui/qevent.h>
#include <QtGui/qwindow.h>

//  void QPlatformCursor::pointerEvent(const QMouseEvent &event)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_cursor_pointer_event(
    QPlatformCursor *self,
    const QMouseEvent *event) {
  self->pointerEvent(*event);
}

#ifndef QT_NO_CURSOR
//  void QPlatformCursor::changeCursor(QCursor *windowCursor, QWindow
//      *window)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_cursor_change_cursor(
    QPlatformCursor *self,
    QCursor *windowCursor,
    QWindow *window) {
  self->changeCursor(windowCursor, window);
}

//  void QPlatformCursor::setOverrideCursor(const QCursor &cursor)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_cursor_set_override_cursor(
    QPlatformCursor *self,
    const QCursor *cursor) {
  self->setOverrideCursor(*cursor);
}

//  void QPlatformCursor::clearOverrideCursor()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_cursor_clear_override_cursor(
    QPlatformCursor *self) {
  self->clearOverrideCursor();
}
#endif  // QT_NO_CURSOR

//  QPoint QPlatformCursor::pos() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_cute_platform_cursor_pos(const QPlatformCursor *self) {
  return new QPoint(self->pos());
}

//  void QPlatformCursor::setPos(const QPoint &pos)
//  Moves the pointer of the mouse.
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_cursor_set_pos(
    QPlatformCursor *self,
    const QPoint *pos) {
  self->setPos(*pos);
}

//  QSize QPlatformCursor::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_platform_cursor_size(const QPlatformCursor *self) {
  return new QSize(self->size());
}

//  static QPlatformCursor::Capabilities QPlatformCursor::capabilities()
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_cursor_capabilities() {
  return static_cast<int>(
      QPlatformCursor::capabilities().toInt());
}

//  static void QPlatformCursor::setCapabilities(Capabilities c)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_cursor_set_capabilities(int c) {
  QPlatformCursor::setCapabilities(
      QPlatformCursor::Capabilities::fromInt(c));
}

//  static void QPlatformCursor::setCapability(Capability c)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_cursor_set_capability(int c) {
  QPlatformCursor::setCapability(
      static_cast<QPlatformCursor::Capability>(c));
}
