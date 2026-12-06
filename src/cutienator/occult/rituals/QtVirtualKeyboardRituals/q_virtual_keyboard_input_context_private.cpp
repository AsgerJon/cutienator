//  Written by dev_tooling.RitualGenerator from the records of QtVirtualKeybo
//  ard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboardinputcontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#include <QtVirtualKeyboard/qvirtualkeyboardinputcontext.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboardinputcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qurl.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QVirtualKeyboardInputContextPrivate that Python can take functions over in. Every QVirtualKeyboardInputContextPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardInputContextPrivateCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardInputContextPrivateCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextPrivateCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextPrivateCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextPrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextPrivateCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextPrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVirtualKeyboardInputContextPrivate : public QVirtualKeyboardInputContextPrivate {
public:
  using QVirtualKeyboardInputContextPrivate::QVirtualKeyboardInputContextPrivate;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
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
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQVirtualKeyboardInputContextPrivateCall0 call = reinterpret_cast<CuteQVirtualKeyboardInputContextPrivateCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQVirtualKeyboardInputContextPrivateCall1 call = reinterpret_cast<CuteQVirtualKeyboardInputContextPrivateCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQVirtualKeyboardInputContextPrivateCall2 call = reinterpret_cast<CuteQVirtualKeyboardInputContextPrivateCall2>(taken[2]);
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
      CuteQVirtualKeyboardInputContextPrivateCall3 call = reinterpret_cast<CuteQVirtualKeyboardInputContextPrivateCall3>(taken[3]);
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
      CuteQVirtualKeyboardInputContextPrivateCall4 call = reinterpret_cast<CuteQVirtualKeyboardInputContextPrivateCall4>(taken[4]);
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
      CuteQVirtualKeyboardInputContextPrivateCall5 call = reinterpret_cast<CuteQVirtualKeyboardInputContextPrivateCall5>(taken[5]);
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
      CuteQVirtualKeyboardInputContextPrivateCall6 call = reinterpret_cast<CuteQVirtualKeyboardInputContextPrivateCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QVirtualKeyboardInputContextPrivate::metaObject();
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
    return QVirtualKeyboardInputContextPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVirtualKeyboardInputContextPrivate::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK35QVirtualKeyboardInputContextPrivate10metaObjectEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return self->metaObject();
}

//  void *QVirtualKeyboardInputContextPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN35QVirtualKeyboardInputContextPrivate11qt_metacastEPKc(
    QVirtualKeyboardInputContextPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVirtualKeyboardInputContextPrivate::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN35QVirtualKeyboardInputContextPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QVirtualKeyboardInputContextPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVirtualKeyboardInputContextPrivate::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN35QVirtualKeyboardInputContextPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVirtualKeyboardInputContextPrivate::tr(s, c, n));
}

//  QVirtualKeyboardInputContext
//      *QVirtualKeyboardInputContextPrivate::q_func()
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContext *ritual_ZN35QVirtualKeyboardInputContextPrivate6q_funcEv(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->q_func();
}

//  const QVirtualKeyboardInputContext
//      *QVirtualKeyboardInputContextPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QVirtualKeyboardInputContext *ritual_ZNK35QVirtualKeyboardInputContextPrivate6q_funcEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return self->q_func();
}

//  void QVirtualKeyboardInputContextPrivate::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate24qt_qmlMarker_uncreatableEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QVirtualKeyboardInputContextPrivate::QVirtualKeyboardInputContextPrivate(
//      QVirtualKeyboardInputContext *q_ptr)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContextPrivate *ritual_ZN35QVirtualKeyboardInputContextPrivateC1EP28QVirtualKeyboardInputContext(
    QVirtualKeyboardInputContext *q_ptr) {
  return new CuteQVirtualKeyboardInputContextPrivate(q_ptr);
}

//  void QVirtualKeyboardInputContextPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate4initEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->init();
}

//  QVirtualKeyboardInputContextPrivate::~QVirtualKeyboardInputContextPrivate
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivateD1Ev(
    QVirtualKeyboardInputContextPrivate *self) {
  delete self;
}

//  bool QVirtualKeyboardInputContextPrivate::focus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK35QVirtualKeyboardInputContextPrivate5focusEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return self->focus();
}

//  void QVirtualKeyboardInputContextPrivate::setFocus(bool focus)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate8setFocusEb(
    QVirtualKeyboardInputContextPrivate *self,
    bool focus) {
  self->setFocus(focus);
}

//  QRectF QVirtualKeyboardInputContextPrivate::keyboardRectangle() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK35QVirtualKeyboardInputContextPrivate17keyboardRectangleEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return new QRectF(self->keyboardRectangle());
}

//  void QVirtualKeyboardInputContextPrivate::setKeyboardRectangle(QRectF
//      rectangle)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate20setKeyboardRectangleE6QRectF(
    QVirtualKeyboardInputContextPrivate *self,
    const QRectF *rectangle) {
  self->setKeyboardRectangle(*rectangle);
}

//  QRectF QVirtualKeyboardInputContextPrivate::previewRectangle() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK35QVirtualKeyboardInputContextPrivate16previewRectangleEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return new QRectF(self->previewRectangle());
}

//  void QVirtualKeyboardInputContextPrivate::setPreviewRectangle(QRectF
//      rectangle)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate19setPreviewRectangleE6QRectF(
    QVirtualKeyboardInputContextPrivate *self,
    const QRectF *rectangle) {
  self->setPreviewRectangle(*rectangle);
}

//  bool QVirtualKeyboardInputContextPrivate::previewVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK35QVirtualKeyboardInputContextPrivate14previewVisibleEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return self->previewVisible();
}

//  void QVirtualKeyboardInputContextPrivate::setPreviewVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate17setPreviewVisibleEb(
    QVirtualKeyboardInputContextPrivate *self,
    bool visible) {
  self->setPreviewVisible(visible);
}

//  QString QVirtualKeyboardInputContextPrivate::locale() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK35QVirtualKeyboardInputContextPrivate6localeEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return new QString(self->locale());
}

//  void QVirtualKeyboardInputContextPrivate::setLocale(const QString
//      &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate9setLocaleERK7QString(
    QVirtualKeyboardInputContextPrivate *self,
    const QString *locale) {
  self->setLocale(*locale);
}

//  QObject *QVirtualKeyboardInputContextPrivate::inputItem() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK35QVirtualKeyboardInputContextPrivate9inputItemEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return self->inputItem();
}

//  QtVirtualKeyboard::ShiftHandler
//      *QVirtualKeyboardInputContextPrivate::shiftHandler() const
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::ShiftHandler *ritual_ZNK35QVirtualKeyboardInputContextPrivate12shiftHandlerEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return self->shiftHandler();
}

//  QtVirtualKeyboard::ShadowInputContext
//      *QVirtualKeyboardInputContextPrivate::shadow() const
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::ShadowInputContext *ritual_ZNK35QVirtualKeyboardInputContextPrivate6shadowEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return self->shadow();
}

//  void QVirtualKeyboardInputContextPrivate::setKeyboardObserver(QVirtualKey
//      boardObserver *keyboardObserver)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate19setKeyboardObserverEP24QVirtualKeyboardObserver(
    QVirtualKeyboardInputContextPrivate *self,
    QVirtualKeyboardObserver *keyboardObserver) {
  self->setKeyboardObserver(keyboardObserver);
}

//  bool QVirtualKeyboardInputContextPrivate::fileExists(const QUrl &fileUrl)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QVirtualKeyboardInputContextPrivate10fileExistsERK4QUrl(
    QVirtualKeyboardInputContextPrivate *self,
    const QUrl *fileUrl) {
  return self->fileExists(*fileUrl);
}

//  bool QVirtualKeyboardInputContextPrivate::hasEnterKeyAction(QObject
//      *item) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK35QVirtualKeyboardInputContextPrivate17hasEnterKeyActionEP7QObject(
    const QVirtualKeyboardInputContextPrivate *self,
    QObject *item) {
  return self->hasEnterKeyAction(item);
}

//  void QVirtualKeyboardInputContextPrivate::registerInputPanel(QObject
//      *inputPanel)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate18registerInputPanelEP7QObject(
    QVirtualKeyboardInputContextPrivate *self,
    QObject *inputPanel) {
  self->registerInputPanel(inputPanel);
}

//  bool QVirtualKeyboardInputContextPrivate::contains(const QPointF &point)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK35QVirtualKeyboardInputContextPrivate8containsERK7QPointF(
    const QVirtualKeyboardInputContextPrivate *self,
    const QPointF *point) {
  return self->contains(*point);
}

//  QtVirtualKeyboard::KeyboardFunctionKey QVirtualKeyboardInputContextPrivat
//      e::keyboardFunctionKey(QtVirtualKeyboard::KeyboardFunction
//      keyboardFunction) const
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::KeyboardFunctionKey ritual_ZNK35QVirtualKeyboardInputContextPrivate19keyboardFunctionKeyEN17QtVirtualKeyboard16KeyboardFunctionE(
    const QVirtualKeyboardInputContextPrivate *self,
    QtVirtualKeyboard::KeyboardFunction keyboardFunction) {
  return self->keyboardFunctionKey(keyboardFunction);
}

//  void QVirtualKeyboardInputContextPrivate::focusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate12focusChangedEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->focusChanged();
}

//  void QVirtualKeyboardInputContextPrivate::keyboardRectangleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate24keyboardRectangleChangedEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->keyboardRectangleChanged();
}

//  void QVirtualKeyboardInputContextPrivate::previewRectangleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate23previewRectangleChangedEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->previewRectangleChanged();
}

//  void QVirtualKeyboardInputContextPrivate::previewVisibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate21previewVisibleChangedEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->previewVisibleChanged();
}

//  void QVirtualKeyboardInputContextPrivate::localeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate13localeChangedEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->localeChanged();
}

//  void QVirtualKeyboardInputContextPrivate::inputItemChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate16inputItemChangedEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->inputItemChanged();
}

//  void QVirtualKeyboardInputContextPrivate::navigationKeyPressed(int key,
//      bool isAutoRepeat)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate20navigationKeyPressedEib(
    QVirtualKeyboardInputContextPrivate *self,
    int key,
    bool isAutoRepeat) {
  self->navigationKeyPressed(key, isAutoRepeat);
}

//  void QVirtualKeyboardInputContextPrivate::navigationKeyReleased(int key,
//      bool isAutoRepeat)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate21navigationKeyReleasedEib(
    QVirtualKeyboardInputContextPrivate *self,
    int key,
    bool isAutoRepeat) {
  self->navigationKeyReleased(key, isAutoRepeat);
}

//  void QVirtualKeyboardInputContextPrivate::hideInputPanel()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate14hideInputPanelEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->hideInputPanel();
}

//  void QVirtualKeyboardInputContextPrivate::updateAvailableLocales(const
//      QStringList &availableLocales)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate22updateAvailableLocalesERK5QListI7QStringE(
    QVirtualKeyboardInputContextPrivate *self,
    const QList<QString> *availableLocales) {
  self->updateAvailableLocales(*availableLocales);
}

//  void QVirtualKeyboardInputContextPrivate::forceCursorPosition(int
//      anchorPosition, int cursorPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate19forceCursorPositionEii(
    QVirtualKeyboardInputContextPrivate *self,
    int anchorPosition,
    int cursorPosition) {
  self->forceCursorPosition(anchorPosition, cursorPosition);
}

//  void QVirtualKeyboardInputContextPrivate::onInputItemChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate18onInputItemChangedEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->onInputItemChanged();
}

//  void QVirtualKeyboardInputContextPrivate::sendPreedit(const QString
//      &text, const QList<QInputMethodEvent::Attribute> &attributes, int
//      replaceFrom, int replaceLength)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate11sendPreeditERK7QStringRK5QListIN17QInputMethodEvent9AttributeEEii(
    QVirtualKeyboardInputContextPrivate *self,
    const QString *text,
    const QList<QInputMethodEvent::Attribute> *attributes,
    int replaceFrom,
    int replaceLength) {
  self->sendPreedit(*text, *attributes, replaceFrom, replaceLength);
}

//  void QVirtualKeyboardInputContextPrivate::sendInputMethodEvent(QInputMeth
//      odEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate20sendInputMethodEventEP17QInputMethodEvent(
    QVirtualKeyboardInputContextPrivate *self,
    QInputMethodEvent *event) {
  self->sendInputMethodEvent(event);
}

//  void QVirtualKeyboardInputContextPrivate::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate5resetEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->reset();
}

//  void QVirtualKeyboardInputContextPrivate::commit()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate6commitEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->commit();
}

//  void QVirtualKeyboardInputContextPrivate::update(Qt::InputMethodQueries
//      queries)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate6updateE6QFlagsIN2Qt16InputMethodQueryEE(
    QVirtualKeyboardInputContextPrivate *self,
    int queries) {
  self->update(QFlags<Qt::InputMethodQuery>::fromInt(queries));
}

//  void
//      QVirtualKeyboardInputContextPrivate::invokeAction(QInputMethod::Actio
//      n action, int cursorPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate12invokeActionEN12QInputMethod6ActionEi(
    QVirtualKeyboardInputContextPrivate *self,
    QInputMethod::Action action,
    int cursorPosition) {
  self->invokeAction(action, cursorPosition);
}

//  void QVirtualKeyboardInputContextPrivate::maybeCloseOnReturn()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate18maybeCloseOnReturnEv(
    QVirtualKeyboardInputContextPrivate *self) {
  self->maybeCloseOnReturn();
}

//  bool QVirtualKeyboardInputContextPrivate::filterEvent(const QEvent
//      *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QVirtualKeyboardInputContextPrivate11filterEventEPK6QEvent(
    QVirtualKeyboardInputContextPrivate *self,
    const QEvent *event) {
  return self->filterEvent(event);
}

//  void QVirtualKeyboardInputContextPrivate::addSelectionAttribute(QList<QIn
//      putMethodEvent::Attribute> &attributes)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate21addSelectionAttributeER5QListIN17QInputMethodEvent9AttributeEE(
    QVirtualKeyboardInputContextPrivate *self,
    QList<QInputMethodEvent::Attribute> *attributes) {
  self->addSelectionAttribute(*attributes);
}

//  bool QVirtualKeyboardInputContextPrivate::testAttribute(const
//      QList<QInputMethodEvent::Attribute> &attributes,
//      QInputMethodEvent::AttributeType attributeType) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK35QVirtualKeyboardInputContextPrivate13testAttributeERK5QListIN17QInputMethodEvent9AttributeEENS1_13AttributeTypeE(
    const QVirtualKeyboardInputContextPrivate *self,
    const QList<QInputMethodEvent::Attribute> *attributes,
    QInputMethodEvent::AttributeType attributeType) {
  return self->testAttribute(*attributes, attributeType);
}

//  int QVirtualKeyboardInputContextPrivate::findAttribute(const
//      QList<QInputMethodEvent::Attribute> &attributes,
//      QInputMethodEvent::AttributeType attributeType) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK35QVirtualKeyboardInputContextPrivate13findAttributeERK5QListIN17QInputMethodEvent9AttributeEENS1_13AttributeTypeE(
    const QVirtualKeyboardInputContextPrivate *self,
    const QList<QInputMethodEvent::Attribute> *attributes,
    QInputMethodEvent::AttributeType attributeType) {
  return self->findAttribute(*attributes, attributeType);
}

//  void QVirtualKeyboardInputContextPrivate::setState(const State &state)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate8setStateERKNS_5StateE(
    QVirtualKeyboardInputContextPrivate *self,
    const QVirtualKeyboardInputContextPrivate::State *state) {
  self->setState(*state);
}

//  void QVirtualKeyboardInputContextPrivate::clearState(const State &state)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate10clearStateERKNS_5StateE(
    QVirtualKeyboardInputContextPrivate *self,
    const QVirtualKeyboardInputContextPrivate::State *state) {
  self->clearState(*state);
}

//  bool QVirtualKeyboardInputContextPrivate::testState(const State &state)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK35QVirtualKeyboardInputContextPrivate9testStateERKNS_5StateE(
    const QVirtualKeyboardInputContextPrivate *self,
    const QVirtualKeyboardInputContextPrivate::State *state) {
  return self->testState(*state);
}

//  bool QVirtualKeyboardInputContextPrivate::isEmptyState() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK35QVirtualKeyboardInputContextPrivate12isEmptyStateEv(
    const QVirtualKeyboardInputContextPrivate *self) {
  return self->isEmptyState();
}

//  void
//      QVirtualKeyboardInputContextPrivate::updateSelectionControlVisible(bo
//      ol inputPanelVisible)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardInputContextPrivate29updateSelectionControlVisibleEb(
    QVirtualKeyboardInputContextPrivate *self,
    bool inputPanelVisible) {
  self->updateSelectionControlVisible(inputPanelVisible);
}

//  a Python function taken by a CuteQVirtualKeyboardInputContextPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVirtualKeyboardInputContextPrivate(
    QVirtualKeyboardInputContextPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVirtualKeyboardInputContextPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QVirtualKeyboardInputContextPrivate, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVirtualKeyboardInputContextPrivate() {
  return &QVirtualKeyboardInputContextPrivate::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qevent.h>

//  reads the data member QVirtualKeyboardInputContext *
//      QVirtualKeyboardInputContextPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContext *ritual_get_35QVirtualKeyboardInputContextPrivate5q_ptr(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QVirtualKeyboardInputContext *
//      QVirtualKeyboardInputContextPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate5q_ptr(
    QVirtualKeyboardInputContextPrivate *self,
    QVirtualKeyboardInputContext *value) {
  self->q_ptr = value;
}

//  reads the data member QtVirtualKeyboard::PlatformInputContext *
//      QVirtualKeyboardInputContextPrivate::platformInputContext
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::PlatformInputContext *ritual_get_35QVirtualKeyboardInputContextPrivate20platformInputContext(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->platformInputContext;
}

//  writes the data member QtVirtualKeyboard::PlatformInputContext *
//      QVirtualKeyboardInputContextPrivate::platformInputContext
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate20platformInputContext(
    QVirtualKeyboardInputContextPrivate *self,
    QtVirtualKeyboard::PlatformInputContext *value) {
  self->platformInputContext = value;
}

//  reads the data member QVirtualKeyboardInputEngine *
//      QVirtualKeyboardInputContextPrivate::inputEngine
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputEngine *ritual_get_35QVirtualKeyboardInputContextPrivate11inputEngine(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->inputEngine;
}

//  writes the data member QVirtualKeyboardInputEngine *
//      QVirtualKeyboardInputContextPrivate::inputEngine
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate11inputEngine(
    QVirtualKeyboardInputContextPrivate *self,
    QVirtualKeyboardInputEngine *value) {
  self->inputEngine = value;
}

//  reads the data member QtVirtualKeyboard::ShiftHandler *
//      QVirtualKeyboardInputContextPrivate::_shiftHandler
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::ShiftHandler *ritual_get_35QVirtualKeyboardInputContextPrivate13_shiftHandler(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->_shiftHandler;
}

//  writes the data member QtVirtualKeyboard::ShiftHandler *
//      QVirtualKeyboardInputContextPrivate::_shiftHandler
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate13_shiftHandler(
    QVirtualKeyboardInputContextPrivate *self,
    QtVirtualKeyboard::ShiftHandler *value) {
  self->_shiftHandler = value;
}

//  reads the data member QRectF
//      QVirtualKeyboardInputContextPrivate::keyboardRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_35QVirtualKeyboardInputContextPrivate12keyboardRect(
    QVirtualKeyboardInputContextPrivate *self) {
  return &self->keyboardRect;
}

//  writes the data member QRectF
//      QVirtualKeyboardInputContextPrivate::keyboardRect
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate12keyboardRect(
    QVirtualKeyboardInputContextPrivate *self,
    const QRectF *value) {
  self->keyboardRect = *value;
}

//  reads the data member QRectF
//      QVirtualKeyboardInputContextPrivate::previewRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_35QVirtualKeyboardInputContextPrivate11previewRect(
    QVirtualKeyboardInputContextPrivate *self) {
  return &self->previewRect;
}

//  writes the data member QRectF
//      QVirtualKeyboardInputContextPrivate::previewRect
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate11previewRect(
    QVirtualKeyboardInputContextPrivate *self,
    const QRectF *value) {
  self->previewRect = *value;
}

//  reads the data member bool
//      QVirtualKeyboardInputContextPrivate::_previewVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_35QVirtualKeyboardInputContextPrivate15_previewVisible(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->_previewVisible;
}

//  writes the data member bool
//      QVirtualKeyboardInputContextPrivate::_previewVisible
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate15_previewVisible(
    QVirtualKeyboardInputContextPrivate *self,
    bool value) {
  self->_previewVisible = value;
}

//  reads the data member bool QVirtualKeyboardInputContextPrivate::animating
extern "C" Q_DECL_EXPORT
bool ritual_get_35QVirtualKeyboardInputContextPrivate9animating(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->animating;
}

//  writes the data member bool
//      QVirtualKeyboardInputContextPrivate::animating
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate9animating(
    QVirtualKeyboardInputContextPrivate *self,
    bool value) {
  self->animating = value;
}

//  reads the data member bool QVirtualKeyboardInputContextPrivate::_focus
extern "C" Q_DECL_EXPORT
bool ritual_get_35QVirtualKeyboardInputContextPrivate6_focus(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->_focus;
}

//  writes the data member bool QVirtualKeyboardInputContextPrivate::_focus
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate6_focus(
    QVirtualKeyboardInputContextPrivate *self,
    bool value) {
  self->_focus = value;
}

//  reads the data member StateFlags
//      QVirtualKeyboardInputContextPrivate::stateFlags
extern "C" Q_DECL_EXPORT
int ritual_get_35QVirtualKeyboardInputContextPrivate10stateFlags(
    QVirtualKeyboardInputContextPrivate *self) {
  return static_cast<int>(self->stateFlags.toInt());
}

//  writes the data member StateFlags
//      QVirtualKeyboardInputContextPrivate::stateFlags
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate10stateFlags(
    QVirtualKeyboardInputContextPrivate *self,
    int value) {
  self->stateFlags = QFlags<QVirtualKeyboardInputContextPrivate::State>::fromInt(value);
}

//  reads the data member int
//      QVirtualKeyboardInputContextPrivate::cursorPosition
extern "C" Q_DECL_EXPORT
int ritual_get_35QVirtualKeyboardInputContextPrivate14cursorPosition(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->cursorPosition;
}

//  writes the data member int
//      QVirtualKeyboardInputContextPrivate::cursorPosition
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate14cursorPosition(
    QVirtualKeyboardInputContextPrivate *self,
    int value) {
  self->cursorPosition = value;
}

//  reads the data member int
//      QVirtualKeyboardInputContextPrivate::anchorPosition
extern "C" Q_DECL_EXPORT
int ritual_get_35QVirtualKeyboardInputContextPrivate14anchorPosition(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->anchorPosition;
}

//  writes the data member int
//      QVirtualKeyboardInputContextPrivate::anchorPosition
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate14anchorPosition(
    QVirtualKeyboardInputContextPrivate *self,
    int value) {
  self->anchorPosition = value;
}

//  reads the data member int
//      QVirtualKeyboardInputContextPrivate::forceAnchorPosition
extern "C" Q_DECL_EXPORT
int ritual_get_35QVirtualKeyboardInputContextPrivate19forceAnchorPosition(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->forceAnchorPosition;
}

//  writes the data member int
//      QVirtualKeyboardInputContextPrivate::forceAnchorPosition
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate19forceAnchorPosition(
    QVirtualKeyboardInputContextPrivate *self,
    int value) {
  self->forceAnchorPosition = value;
}

//  reads the data member int
//      QVirtualKeyboardInputContextPrivate::_forceCursorPosition
extern "C" Q_DECL_EXPORT
int ritual_get_35QVirtualKeyboardInputContextPrivate20_forceCursorPosition(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->_forceCursorPosition;
}

//  writes the data member int
//      QVirtualKeyboardInputContextPrivate::_forceCursorPosition
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate20_forceCursorPosition(
    QVirtualKeyboardInputContextPrivate *self,
    int value) {
  self->_forceCursorPosition = value;
}

//  reads the data member Qt::InputMethodHints
//      QVirtualKeyboardInputContextPrivate::inputMethodHints
extern "C" Q_DECL_EXPORT
int ritual_get_35QVirtualKeyboardInputContextPrivate16inputMethodHints(
    QVirtualKeyboardInputContextPrivate *self) {
  return static_cast<int>(self->inputMethodHints.toInt());
}

//  writes the data member Qt::InputMethodHints
//      QVirtualKeyboardInputContextPrivate::inputMethodHints
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate16inputMethodHints(
    QVirtualKeyboardInputContextPrivate *self,
    int value) {
  self->inputMethodHints = QFlags<Qt::InputMethodHint>::fromInt(value);
}

//  reads the data member QString
//      QVirtualKeyboardInputContextPrivate::preeditText
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QVirtualKeyboardInputContextPrivate11preeditText(
    QVirtualKeyboardInputContextPrivate *self) {
  return new QString(self->preeditText);
}

//  writes the data member QString
//      QVirtualKeyboardInputContextPrivate::preeditText
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate11preeditText(
    QVirtualKeyboardInputContextPrivate *self,
    const QString *value) {
  self->preeditText = *value;
}

//  reads the data member QList<QInputMethodEvent::Attribute>
//      QVirtualKeyboardInputContextPrivate::preeditTextAttributes
extern "C" Q_DECL_EXPORT
QList<QInputMethodEvent::Attribute> *ritual_get_35QVirtualKeyboardInputContextPrivate21preeditTextAttributes(
    QVirtualKeyboardInputContextPrivate *self) {
  return &self->preeditTextAttributes;
}

//  writes the data member QList<QInputMethodEvent::Attribute>
//      QVirtualKeyboardInputContextPrivate::preeditTextAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate21preeditTextAttributes(
    QVirtualKeyboardInputContextPrivate *self,
    const QList<QInputMethodEvent::Attribute> *value) {
  self->preeditTextAttributes = *value;
}

//  reads the data member QString
//      QVirtualKeyboardInputContextPrivate::surroundingText
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QVirtualKeyboardInputContextPrivate15surroundingText(
    QVirtualKeyboardInputContextPrivate *self) {
  return new QString(self->surroundingText);
}

//  writes the data member QString
//      QVirtualKeyboardInputContextPrivate::surroundingText
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate15surroundingText(
    QVirtualKeyboardInputContextPrivate *self,
    const QString *value) {
  self->surroundingText = *value;
}

//  reads the data member QString
//      QVirtualKeyboardInputContextPrivate::selectedText
extern "C" Q_DECL_EXPORT
QString *ritual_get_35QVirtualKeyboardInputContextPrivate12selectedText(
    QVirtualKeyboardInputContextPrivate *self) {
  return new QString(self->selectedText);
}

//  writes the data member QString
//      QVirtualKeyboardInputContextPrivate::selectedText
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate12selectedText(
    QVirtualKeyboardInputContextPrivate *self,
    const QString *value) {
  self->selectedText = *value;
}

//  reads the data member QRectF
//      QVirtualKeyboardInputContextPrivate::anchorRectangle
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_35QVirtualKeyboardInputContextPrivate15anchorRectangle(
    QVirtualKeyboardInputContextPrivate *self) {
  return &self->anchorRectangle;
}

//  writes the data member QRectF
//      QVirtualKeyboardInputContextPrivate::anchorRectangle
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate15anchorRectangle(
    QVirtualKeyboardInputContextPrivate *self,
    const QRectF *value) {
  self->anchorRectangle = *value;
}

//  reads the data member QRectF
//      QVirtualKeyboardInputContextPrivate::cursorRectangle
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_35QVirtualKeyboardInputContextPrivate15cursorRectangle(
    QVirtualKeyboardInputContextPrivate *self) {
  return &self->cursorRectangle;
}

//  writes the data member QRectF
//      QVirtualKeyboardInputContextPrivate::cursorRectangle
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate15cursorRectangle(
    QVirtualKeyboardInputContextPrivate *self,
    const QRectF *value) {
  self->cursorRectangle = *value;
}

//  reads the data member bool
//      QVirtualKeyboardInputContextPrivate::selectionControlVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_35QVirtualKeyboardInputContextPrivate23selectionControlVisible(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->selectionControlVisible;
}

//  writes the data member bool
//      QVirtualKeyboardInputContextPrivate::selectionControlVisible
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate23selectionControlVisible(
    QVirtualKeyboardInputContextPrivate *self,
    bool value) {
  self->selectionControlVisible = value;
}

//  reads the data member bool
//      QVirtualKeyboardInputContextPrivate::anchorRectIntersectsClipRect
extern "C" Q_DECL_EXPORT
bool ritual_get_35QVirtualKeyboardInputContextPrivate28anchorRectIntersectsClipRect(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->anchorRectIntersectsClipRect;
}

//  writes the data member bool
//      QVirtualKeyboardInputContextPrivate::anchorRectIntersectsClipRect
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate28anchorRectIntersectsClipRect(
    QVirtualKeyboardInputContextPrivate *self,
    bool value) {
  self->anchorRectIntersectsClipRect = value;
}

//  reads the data member bool
//      QVirtualKeyboardInputContextPrivate::cursorRectIntersectsClipRect
extern "C" Q_DECL_EXPORT
bool ritual_get_35QVirtualKeyboardInputContextPrivate28cursorRectIntersectsClipRect(
    QVirtualKeyboardInputContextPrivate *self) {
  return self->cursorRectIntersectsClipRect;
}

//  writes the data member bool
//      QVirtualKeyboardInputContextPrivate::cursorRectIntersectsClipRect
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate28cursorRectIntersectsClipRect(
    QVirtualKeyboardInputContextPrivate *self,
    bool value) {
  self->cursorRectIntersectsClipRect = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<int>
//      QVirtualKeyboardInputContextPrivate::activeNavigationKeys
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_get_35QVirtualKeyboardInputContextPrivate20activeNavigationKeys(
    QVirtualKeyboardInputContextPrivate *self) {
  return &self->activeNavigationKeys;
}

//  writes the data member QSet<int>
//      QVirtualKeyboardInputContextPrivate::activeNavigationKeys
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate20activeNavigationKeys(
    QVirtualKeyboardInputContextPrivate *self,
    const QSet<int> *value) {
  self->activeNavigationKeys = *value;
}

//  reads the data member QSet<quint32>
//      QVirtualKeyboardInputContextPrivate::activeKeys
extern "C" Q_DECL_EXPORT
QSet<unsigned int> *ritual_get_35QVirtualKeyboardInputContextPrivate10activeKeys(
    QVirtualKeyboardInputContextPrivate *self) {
  return &self->activeKeys;
}

//  writes the data member QSet<quint32>
//      QVirtualKeyboardInputContextPrivate::activeKeys
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate10activeKeys(
    QVirtualKeyboardInputContextPrivate *self,
    const QSet<unsigned int> *value) {
  self->activeKeys = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#include <QtVirtualKeyboard/qvirtualkeyboardobserver.h>

//  reads the data member QPointer<QObject>
//      QVirtualKeyboardInputContextPrivate::inputPanel
extern "C" Q_DECL_EXPORT
QObject *ritual_get_35QVirtualKeyboardInputContextPrivate10inputPanel(
    QVirtualKeyboardInputContextPrivate *self) {
  return (self->inputPanel).data();
}

//  writes the data member QPointer<QObject>
//      QVirtualKeyboardInputContextPrivate::inputPanel
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate10inputPanel(
    QVirtualKeyboardInputContextPrivate *self,
    QObject *value) {
  self->inputPanel = QPointer<QObject>(value);
}

//  reads the data member QPointer<QQuickItem>
//      QVirtualKeyboardInputContextPrivate::dimmer
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_35QVirtualKeyboardInputContextPrivate6dimmer(
    QVirtualKeyboardInputContextPrivate *self) {
  return (self->dimmer).data();
}

//  writes the data member QPointer<QQuickItem>
//      QVirtualKeyboardInputContextPrivate::dimmer
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate6dimmer(
    QVirtualKeyboardInputContextPrivate *self,
    QQuickItem *value) {
  self->dimmer = QPointer<QQuickItem>(value);
}

//  reads the data member QPointer<QVirtualKeyboardObserver>
//      QVirtualKeyboardInputContextPrivate::keyboardObserver
extern "C" Q_DECL_EXPORT
QVirtualKeyboardObserver *ritual_get_35QVirtualKeyboardInputContextPrivate16keyboardObserver(
    QVirtualKeyboardInputContextPrivate *self) {
  return (self->keyboardObserver).data();
}

//  writes the data member QPointer<QVirtualKeyboardObserver>
//      QVirtualKeyboardInputContextPrivate::keyboardObserver
extern "C" Q_DECL_EXPORT
void ritual_set_35QVirtualKeyboardInputContextPrivate16keyboardObserver(
    QVirtualKeyboardInputContextPrivate *self,
    QVirtualKeyboardObserver *value) {
  self->keyboardObserver = QPointer<QVirtualKeyboardObserver>(value);
}
