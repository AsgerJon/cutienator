//  Written by dev_tooling.RitualGenerator from the records of QtVirtualKeybo
//  ard/6.12.0/QtVirtualKeyboard/private/desktopinputselectioncontrol_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/desktopinputselectioncontrol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QtVirtualKeyboard::DesktopInputSelectionControl may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQtVirtualKeyboard_DesktopInputSelectionControl : QtVirtualKeyboard::DesktopInputSelectionControl {
  using QtVirtualKeyboard::DesktopInputSelectionControl::eventFilter;
};

//  A QtVirtualKeyboard::DesktopInputSelectionControl that Python can take functions over in. Every QtVirtualKeyboard::DesktopInputSelectionControl
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtVirtualKeyboard_DesktopInputSelectionControlCall0)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtVirtualKeyboard_DesktopInputSelectionControlCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_DesktopInputSelectionControlCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_DesktopInputSelectionControlCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_DesktopInputSelectionControlCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_DesktopInputSelectionControlCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_DesktopInputSelectionControlCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtVirtualKeyboard_DesktopInputSelectionControl : public QtVirtualKeyboard::DesktopInputSelectionControl {
public:
  using QtVirtualKeyboard::DesktopInputSelectionControl::DesktopInputSelectionControl;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool
  //      QtVirtualKeyboard::DesktopInputSelectionControl::eventFilter(QObj
  //      ect *object, QEvent *event)
  bool eventFilter(QObject *object, QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQtVirtualKeyboard_DesktopInputSelectionControlCall0 call = reinterpret_cast<CuteQtVirtualKeyboard_DesktopInputSelectionControlCall0>(taken[0]);
      bool given = call(this, object, event, &handled);
      if (handled) return given;
    }
    return QtVirtualKeyboard::DesktopInputSelectionControl::eventFilter(object, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQtVirtualKeyboard_DesktopInputSelectionControlCall1 call = reinterpret_cast<CuteQtVirtualKeyboard_DesktopInputSelectionControlCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQtVirtualKeyboard_DesktopInputSelectionControlCall2 call = reinterpret_cast<CuteQtVirtualKeyboard_DesktopInputSelectionControlCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQtVirtualKeyboard_DesktopInputSelectionControlCall3 call = reinterpret_cast<CuteQtVirtualKeyboard_DesktopInputSelectionControlCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQtVirtualKeyboard_DesktopInputSelectionControlCall4 call = reinterpret_cast<CuteQtVirtualKeyboard_DesktopInputSelectionControlCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQtVirtualKeyboard_DesktopInputSelectionControlCall5 call = reinterpret_cast<CuteQtVirtualKeyboard_DesktopInputSelectionControlCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQtVirtualKeyboard_DesktopInputSelectionControlCall6 call = reinterpret_cast<CuteQtVirtualKeyboard_DesktopInputSelectionControlCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QtVirtualKeyboard::DesktopInputSelectionControl::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QtVirtualKeyboard::DesktopInputSelectionControl::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *QtVirtualKeyboard::DesktopInputSelectionControl::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QtVirtualKeyboard28DesktopInputSelectionControl10metaObjectEv(
    const QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return self->metaObject();
}

//  void *QtVirtualKeyboard::DesktopInputSelectionControl::qt_metacast(const
//      char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl11qt_metacastEPKc(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QtVirtualKeyboard::DesktopInputSelectionControl::qt_metacall(QMetaObj
//      ect::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl11qt_metacallEN11QMetaObject4CallEiPPv(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QtVirtualKeyboard::DesktopInputSelectionControl::tr(const char
//      *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      QtVirtualKeyboard::DesktopInputSelectionControl::tr(
          s,
          c,
          n));
}

//  QtVirtualKeyboard::DesktopInputSelectionControl::DesktopInputSelectionCon
//      trol(QObject *parent, QVirtualKeyboardInputContext *inputContext)
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::DesktopInputSelectionControl *ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControlC1EP7QObjectP28QVirtualKeyboardInputContext(
    QObject *parent,
    QVirtualKeyboardInputContext *inputContext) {
  return new CuteQtVirtualKeyboard_DesktopInputSelectionControl(
      parent,
      inputContext);
}

//  QtVirtualKeyboard::DesktopInputSelectionControl::~DesktopInputSelectionCo
//      ntrol()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControlD1Ev(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  delete self;
}

//  void QtVirtualKeyboard::DesktopInputSelectionControl::createHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl13createHandlesEv(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  self->createHandles();
}

//  void QtVirtualKeyboard::DesktopInputSelectionControl::destroyHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl14destroyHandlesEv(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  self->destroyHandles();
}

//  void QtVirtualKeyboard::DesktopInputSelectionControl::setEnabled(bool
//      enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl10setEnabledEb(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    bool enable) {
  self->setEnabled(enable);
}

//  QImage *QtVirtualKeyboard::DesktopInputSelectionControl::handleImage()
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl11handleImageEv(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return self->handleImage();
}

//  void QtVirtualKeyboard::DesktopInputSelectionControl::updateAnchorHandleP
//      osition()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl26updateAnchorHandlePositionEv(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  self->updateAnchorHandlePosition();
}

//  void QtVirtualKeyboard::DesktopInputSelectionControl::updateCursorHandleP
//      osition()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl26updateCursorHandlePositionEv(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  self->updateCursorHandlePosition();
}

//  void QtVirtualKeyboard::DesktopInputSelectionControl::updateVisibility()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl16updateVisibilityEv(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  self->updateVisibility();
}

//  void QtVirtualKeyboard::DesktopInputSelectionControl::reloadGraphics()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl14reloadGraphicsEv(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  self->reloadGraphics();
}

//  bool QtVirtualKeyboard::DesktopInputSelectionControl::eventFilter(QObject
//      *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl11eventFilterEP7QObjectP6QEvent(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    QObject *object,
    QEvent *event) {
  return self->eventFilter(object, event);
}

//  QRect QtVirtualKeyboard::DesktopInputSelectionControl::anchorHandleRect()
//      const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK17QtVirtualKeyboard28DesktopInputSelectionControl16anchorHandleRectEv(
    const QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return new QRect(self->anchorHandleRect());
}

//  QRect QtVirtualKeyboard::DesktopInputSelectionControl::cursorHandleRect()
//      const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK17QtVirtualKeyboard28DesktopInputSelectionControl16cursorHandleRectEv(
    const QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return new QRect(self->cursorHandleRect());
}

//  QRect QtVirtualKeyboard::DesktopInputSelectionControl::handleRectForCurso
//      rRect(const QRectF &cursorRect) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK17QtVirtualKeyboard28DesktopInputSelectionControl23handleRectForCursorRectERK6QRectF(
    const QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const QRectF *cursorRect) {
  return new QRect(self->handleRectForCursorRect(*cursorRect));
}

//  a Python function taken by a
//      CuteQtVirtualKeyboard_DesktopInputSelectionControl, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtVirtualKeyboard_DesktopInputSelectionControl(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtVirtualKeyboard_DesktopInputSelectionControl *>(self)->take(key, call);
}

//  the method list moc wrote for
//      QtVirtualKeyboard::DesktopInputSelectionControl, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtVirtualKeyboard_DesktopInputSelectionControl() {
  return &QtVirtualKeyboard::DesktopInputSelectionControl::staticMetaObject;
}

//  bool QtVirtualKeyboard::DesktopInputSelectionControl::eventFilter(QObject
//      *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QtVirtualKeyboard28DesktopInputSelectionControl11eventFilterEP7QObjectP6QEvent(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    QObject *object,
    QEvent *event) {
  return static_cast<OwnQtVirtualKeyboard_DesktopInputSelectionControl *>(self)->OwnQtVirtualKeyboard_DesktopInputSelectionControl::eventFilter(
      object,
      event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qimage.h>
#include <QtCore/qpoint.h>
#include <QtGui/qevent.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  reads the data member QVirtualKeyboardInputContext *
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_inputContext
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContext *ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl14m_inputContext(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return self->m_inputContext;
}

//  writes the data member QVirtualKeyboardInputContext *
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_inputContext
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl14m_inputContext(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    QVirtualKeyboardInputContext *value) {
  self->m_inputContext = value;
}

//  reads the data member QImage
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl13m_handleImage(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return &self->m_handleImage;
}

//  writes the data member QImage
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleImage
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl13m_handleImage(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const QImage *value) {
  self->m_handleImage = *value;
}

//  reads the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleState
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl13m_handleState(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return self->m_handleState;
}

//  writes the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleState
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl13m_handleState(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    unsigned int value) {
  self->m_handleState = value;
}

//  reads the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_currentDragHandle
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl19m_currentDragHandle(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return self->m_currentDragHandle;
}

//  writes the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_currentDragHandle
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl19m_currentDragHandle(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    unsigned int value) {
  self->m_currentDragHandle = value;
}

//  reads the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_enabled
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl9m_enabled(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return self->m_enabled;
}

//  writes the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl9m_enabled(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    unsigned int value) {
  self->m_enabled = value;
}

//  reads the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_anchorHandleVisibl
//      e
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl21m_anchorHandleVisible(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return self->m_anchorHandleVisible;
}

//  writes the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_anchorHandleVisibl
//      e
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl21m_anchorHandleVisible(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    unsigned int value) {
  self->m_anchorHandleVisible = value;
}

//  reads the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_cursorHandleVisibl
//      e
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl21m_cursorHandleVisible(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return self->m_cursorHandleVisible;
}

//  writes the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_cursorHandleVisibl
//      e
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl21m_cursorHandleVisible(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    unsigned int value) {
  self->m_cursorHandleVisible = value;
}

//  reads the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_eventFilterEnabled
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl20m_eventFilterEnabled(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return self->m_eventFilterEnabled;
}

//  writes the data member unsigned int
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_eventFilterEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl20m_eventFilterEnabled(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    unsigned int value) {
  self->m_eventFilterEnabled = value;
}

//  reads the data member QPoint
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_otherSelectionPoin
//      t
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl21m_otherSelectionPoint(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return &self->m_otherSelectionPoint;
}

//  writes the data member QPoint
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_otherSelectionPoin
//      t
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl21m_otherSelectionPoint(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const QPoint *value) {
  self->m_otherSelectionPoint = *value;
}

//  reads the data member QList<QMouseEvent *>
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_eventQueue
extern "C" Q_DECL_EXPORT
QList<QMouseEvent *> *ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl12m_eventQueue(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return &self->m_eventQueue;
}

//  writes the data member QList<QMouseEvent *>
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_eventQueue
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl12m_eventQueue(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const QList<QMouseEvent *> *value) {
  self->m_eventQueue = *value;
}

//  reads the data member QPoint QtVirtualKeyboard::DesktopInputSelectionCont
//      rol::m_distanceBetweenMouseAndCursor
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl31m_distanceBetweenMouseAndCursor(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return &self->m_distanceBetweenMouseAndCursor;
}

//  writes the data member QPoint QtVirtualKeyboard::DesktopInputSelectionCon
//      trol::m_distanceBetweenMouseAndCursor
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl31m_distanceBetweenMouseAndCursor(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const QPoint *value) {
  self->m_distanceBetweenMouseAndCursor = *value;
}

//  reads the data member QPoint QtVirtualKeyboard::DesktopInputSelectionCont
//      rol::m_handleDragStartedPosition
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl27m_handleDragStartedPosition(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return &self->m_handleDragStartedPosition;
}

//  writes the data member QPoint QtVirtualKeyboard::DesktopInputSelectionCon
//      trol::m_handleDragStartedPosition
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl27m_handleDragStartedPosition(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const QPoint *value) {
  self->m_handleDragStartedPosition = *value;
}

//  reads the data member QSize
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleWindowSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl18m_handleWindowSize(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return &self->m_handleWindowSize;
}

//  writes the data member QSize
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleWindowSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl18m_handleWindowSize(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const QSize *value) {
  self->m_handleWindowSize = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/inputselectionhandle_p.h>

//  reads the data member QSharedPointer<InputSelectionHandle>
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_anchorSelectionHan
//      dle
extern "C" Q_DECL_EXPORT
QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> *ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl23m_anchorSelectionHandle(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return new QSharedPointer<QtVirtualKeyboard::InputSelectionHandle>(self->m_anchorSelectionHandle);
}

//  writes the data member QSharedPointer<InputSelectionHandle>
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_anchorSelectionHan
//      dle
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl23m_anchorSelectionHandle(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> *value) {
  self->m_anchorSelectionHandle = value ? *value : QSharedPointer<QtVirtualKeyboard::InputSelectionHandle>();
}

//  reads the data member QSharedPointer<InputSelectionHandle>
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_cursorSelectionHan
//      dle
extern "C" Q_DECL_EXPORT
QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> *ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl23m_cursorSelectionHandle(
    QtVirtualKeyboard::DesktopInputSelectionControl *self) {
  return new QSharedPointer<QtVirtualKeyboard::InputSelectionHandle>(self->m_cursorSelectionHandle);
}

//  writes the data member QSharedPointer<InputSelectionHandle>
//      QtVirtualKeyboard::DesktopInputSelectionControl::m_cursorSelectionHan
//      dle
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl23m_cursorSelectionHandle(
    QtVirtualKeyboard::DesktopInputSelectionControl *self,
    const QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> *value) {
  self->m_cursorSelectionHandle = value ? *value : QSharedPointer<QtVirtualKeyboard::InputSelectionHandle>();
}

//  a QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::InputSelectionHandle *ritual_get_QtVirtualKeyboard_DesktopInputSelectionControl__qsp_QtVirtualKeyboard_InputSelectionHandle(
    QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> *self) {
  return self->get();
}

//  a QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> *ritual_share_QtVirtualKeyboard_DesktopInputSelectionControl__qsp_QtVirtualKeyboard_InputSelectionHandle(
    QtVirtualKeyboard::InputSelectionHandle *self) {
  return new QSharedPointer<QtVirtualKeyboard::InputSelectionHandle>(self);
}

//  a QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QtVirtualKeyboard_DesktopInputSelectionControl__qsp_QtVirtualKeyboard_InputSelectionHandle(
    QSharedPointer<QtVirtualKeyboard::InputSelectionHandle> *self) {
  delete self;
}
