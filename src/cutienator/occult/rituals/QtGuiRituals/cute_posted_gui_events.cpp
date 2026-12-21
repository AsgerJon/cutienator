//  Written by hand on 2026-12-21 (the ledger's P190): the copies of the
//  event classes of QtGui handed to Qt as a program posts one; see
//  'cute_posted_events.cpp' of QtCore.
#include <QtGui/qevent.h>
#include <cstring>
#include <typeinfo>

//  What stands for an event of a program in Qt's hands: a C++ copy of it,
//  of the very class a function of Qt casts it to, made by Qt's own copy
//  constructor, and tells as it begins and as Qt deletes it, whichever
//  thread that is in.
typedef void (*CutePostedNote)(const void *, long long, bool);
template <class EventClass>
class CutePostedCopy final : public EventClass {
public:
  CutePostedCopy(const EventClass &other, void *note, long long key)
      : EventClass(other),
        cuteNote(reinterpret_cast<CutePostedNote>(note)),
        cuteKey(key) {
    cuteNote(static_cast<const QEvent *>(this), cuteKey, true);
  }
  ~CutePostedCopy() override {
    cuteNote(static_cast<const QEvent *>(this), cuteKey, false);
  }

private:
  CutePostedNote cuteNote;
  long long cuteKey;
};

//  The copy, or nothing where the C++ event is of another class than its
//  cute object says: one of a class of Qt's own, as the event of a queued
//  signal, handed to Python as a QEvent. A copy of its QEvent alone would
//  be read by Qt as the whole. A Cute++ class is Python's own.
template <class EventClass>
static QEvent *cutePostedCopy(
    const QEvent *event, void *note, long long key) {
  const std::type_info &real = typeid(*event);
  if (real != typeid(EventClass) && !std::strstr(real.name(), "Cute")) {
    return nullptr;
  }
  return new CutePostedCopy<EventClass>(
      *static_cast<const EventClass *>(event), note, key);
}

//  The copy of an event to hand Qt, for the cute class of Qt it is built
//  on, by its name in Qt; nothing for a class that is not here.
extern "C" Q_DECL_EXPORT
QEvent *ritual_cute_posted_gui_copy(
    const QEvent *event, const char *name, void *note, long long key) {
  if (!std::strcmp(name, "QInputEvent")) {
    return cutePostedCopy<QInputEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QPointerEvent")) {
    return cutePostedCopy<QPointerEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QSinglePointEvent")) {
    return cutePostedCopy<QSinglePointEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QEnterEvent")) {
    return cutePostedCopy<QEnterEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QMouseEvent")) {
    return cutePostedCopy<QMouseEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QHoverEvent")) {
    return cutePostedCopy<QHoverEvent>(event, note, key);
  }
#if QT_CONFIG(wheelevent)
  if (!std::strcmp(name, "QWheelEvent")) {
    return cutePostedCopy<QWheelEvent>(event, note, key);
  }
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(tabletevent)
  if (!std::strcmp(name, "QTabletEvent")) {
    return cutePostedCopy<QTabletEvent>(event, note, key);
  }
#endif  // QT_CONFIG(tabletevent)
#if QT_CONFIG(gestures)
  if (!std::strcmp(name, "QNativeGestureEvent")) {
    return cutePostedCopy<QNativeGestureEvent>(event, note, key);
  }
#endif  // QT_CONFIG(gestures)
  if (!std::strcmp(name, "QKeyEvent")) {
    return cutePostedCopy<QKeyEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QFocusEvent")) {
    return cutePostedCopy<QFocusEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QPaintEvent")) {
    return cutePostedCopy<QPaintEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QMoveEvent")) {
    return cutePostedCopy<QMoveEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QExposeEvent")) {
    return cutePostedCopy<QExposeEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QPlatformSurfaceEvent")) {
    return cutePostedCopy<QPlatformSurfaceEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QResizeEvent")) {
    return cutePostedCopy<QResizeEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QCloseEvent")) {
    return cutePostedCopy<QCloseEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QIconDragEvent")) {
    return cutePostedCopy<QIconDragEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QShowEvent")) {
    return cutePostedCopy<QShowEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QHideEvent")) {
    return cutePostedCopy<QHideEvent>(event, note, key);
  }
#if !defined(QT_NO_CONTEXTMENU)
  if (!std::strcmp(name, "QContextMenuEvent")) {
    return cutePostedCopy<QContextMenuEvent>(event, note, key);
  }
#endif  // !defined(QT_NO_CONTEXTMENU)
#if !defined(QT_NO_INPUTMETHOD)
  if (!std::strcmp(name, "QInputMethodEvent")) {
    return cutePostedCopy<QInputMethodEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QInputMethodQueryEvent")) {
    return cutePostedCopy<QInputMethodQueryEvent>(event, note, key);
  }
#endif  // !defined(QT_NO_INPUTMETHOD)
#if QT_CONFIG(draganddrop)
  if (!std::strcmp(name, "QDropEvent")) {
    return cutePostedCopy<QDropEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QDragMoveEvent")) {
    return cutePostedCopy<QDragMoveEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QDragEnterEvent")) {
    return cutePostedCopy<QDragEnterEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QDragLeaveEvent")) {
    return cutePostedCopy<QDragLeaveEvent>(event, note, key);
  }
#endif  // QT_CONFIG(draganddrop)
  if (!std::strcmp(name, "QHelpEvent")) {
    return cutePostedCopy<QHelpEvent>(event, note, key);
  }
#if !defined(QT_NO_STATUSTIP)
  if (!std::strcmp(name, "QStatusTipEvent")) {
    return cutePostedCopy<QStatusTipEvent>(event, note, key);
  }
#endif  // !defined(QT_NO_STATUSTIP)
#if QT_CONFIG(whatsthis)
  if (!std::strcmp(name, "QWhatsThisClickedEvent")) {
    return cutePostedCopy<QWhatsThisClickedEvent>(event, note, key);
  }
#endif  // QT_CONFIG(whatsthis)
#if QT_CONFIG(action)
  if (!std::strcmp(name, "QActionEvent")) {
    return cutePostedCopy<QActionEvent>(event, note, key);
  }
#endif  // QT_CONFIG(action)
  if (!std::strcmp(name, "QFileOpenEvent")) {
    return cutePostedCopy<QFileOpenEvent>(event, note, key);
  }
#if !defined(QT_NO_TOOLBAR)
  if (!std::strcmp(name, "QToolBarChangeEvent")) {
    return cutePostedCopy<QToolBarChangeEvent>(event, note, key);
  }
#endif  // !defined(QT_NO_TOOLBAR)
#if QT_CONFIG(shortcut)
  if (!std::strcmp(name, "QShortcutEvent")) {
    return cutePostedCopy<QShortcutEvent>(event, note, key);
  }
#endif  // QT_CONFIG(shortcut)
  if (!std::strcmp(name, "QWindowStateChangeEvent")) {
    return cutePostedCopy<QWindowStateChangeEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QTouchEvent")) {
    return cutePostedCopy<QTouchEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QScrollPrepareEvent")) {
    return cutePostedCopy<QScrollPrepareEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QScrollEvent")) {
    return cutePostedCopy<QScrollEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QScreenOrientationChangeEvent")) {
    return cutePostedCopy<QScreenOrientationChangeEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QApplicationStateChangeEvent")) {
    return cutePostedCopy<QApplicationStateChangeEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QChildWindowEvent")) {
    return cutePostedCopy<QChildWindowEvent>(event, note, key);
  }
  return nullptr;
}
