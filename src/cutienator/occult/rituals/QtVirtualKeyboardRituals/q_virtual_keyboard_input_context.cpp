//  Written by dev_tooling.RitualGenerator from the records of
//  QtVirtualKeyboard/qvirtualkeyboardinputcontext.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#include <QtVirtualKeyboard/qvirtualkeyboardinputcontext.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QString>
#include <QtCore/QList>
#include <QtGui/QInputMethodEvent>

//  A QVirtualKeyboardInputContext that Python can take functions over in. Every QVirtualKeyboardInputContext
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardInputContextCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardInputContextCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputContextCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVirtualKeyboardInputContext : public QVirtualKeyboardInputContext {
public:
  using QVirtualKeyboardInputContext::QVirtualKeyboardInputContext;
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
      CuteQVirtualKeyboardInputContextCall0 call = reinterpret_cast<CuteQVirtualKeyboardInputContextCall0>(taken[0]);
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
      CuteQVirtualKeyboardInputContextCall1 call = reinterpret_cast<CuteQVirtualKeyboardInputContextCall1>(taken[1]);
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
      CuteQVirtualKeyboardInputContextCall2 call = reinterpret_cast<CuteQVirtualKeyboardInputContextCall2>(taken[2]);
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
      CuteQVirtualKeyboardInputContextCall3 call = reinterpret_cast<CuteQVirtualKeyboardInputContextCall3>(taken[3]);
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
      CuteQVirtualKeyboardInputContextCall4 call = reinterpret_cast<CuteQVirtualKeyboardInputContextCall4>(taken[4]);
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
      CuteQVirtualKeyboardInputContextCall5 call = reinterpret_cast<CuteQVirtualKeyboardInputContextCall5>(taken[5]);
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
      CuteQVirtualKeyboardInputContextCall6 call = reinterpret_cast<CuteQVirtualKeyboardInputContextCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QVirtualKeyboardInputContext::metaObject();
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
    return QVirtualKeyboardInputContext::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVirtualKeyboardInputContext::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QVirtualKeyboardInputContext10metaObjectEv(
    const QVirtualKeyboardInputContext *self) {
  return self->metaObject();
}

//  void *QVirtualKeyboardInputContext::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QVirtualKeyboardInputContext11qt_metacastEPKc(
    QVirtualKeyboardInputContext *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVirtualKeyboardInputContext::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QVirtualKeyboardInputContext11qt_metacallEN11QMetaObject4CallEiPPv(
    QVirtualKeyboardInputContext *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVirtualKeyboardInputContext::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QVirtualKeyboardInputContext2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVirtualKeyboardInputContext::tr(s, c, n));
}

//  QVirtualKeyboardInputContextPrivate
//      *QVirtualKeyboardInputContext::d_func()
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContextPrivate *ritual_ZN28QVirtualKeyboardInputContext6d_funcEv(
    QVirtualKeyboardInputContext *self) {
  return self->d_func();
}

//  const QVirtualKeyboardInputContextPrivate
//      *QVirtualKeyboardInputContext::d_func() const
extern "C" Q_DECL_EXPORT
const QVirtualKeyboardInputContextPrivate *ritual_ZNK28QVirtualKeyboardInputContext6d_funcEv(
    const QVirtualKeyboardInputContext *self) {
  return self->d_func();
}

//  void QVirtualKeyboardInputContext::qt_qmlMarker_singleton()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext22qt_qmlMarker_singletonEv(
    QVirtualKeyboardInputContext *self) {
  self->qt_qmlMarker_singleton();
}

//  QVirtualKeyboardInputContext::QVirtualKeyboardInputContext(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContext *ritual_ZN28QVirtualKeyboardInputContextC1EP7QObject(
    QObject *parent) {
  return new CuteQVirtualKeyboardInputContext(parent);
}

//  QVirtualKeyboardInputContext::~QVirtualKeyboardInputContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContextD1Ev(
    QVirtualKeyboardInputContext *self) {
  delete self;
}

//  bool QVirtualKeyboardInputContext::isShiftActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QVirtualKeyboardInputContext13isShiftActiveEv(
    const QVirtualKeyboardInputContext *self) {
  return self->isShiftActive();
}

//  bool QVirtualKeyboardInputContext::isCapsLockActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QVirtualKeyboardInputContext16isCapsLockActiveEv(
    const QVirtualKeyboardInputContext *self) {
  return self->isCapsLockActive();
}

//  bool QVirtualKeyboardInputContext::isUppercase() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QVirtualKeyboardInputContext11isUppercaseEv(
    const QVirtualKeyboardInputContext *self) {
  return self->isUppercase();
}

//  int QVirtualKeyboardInputContext::anchorPosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QVirtualKeyboardInputContext14anchorPositionEv(
    const QVirtualKeyboardInputContext *self) {
  return self->anchorPosition();
}

//  int QVirtualKeyboardInputContext::cursorPosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QVirtualKeyboardInputContext14cursorPositionEv(
    const QVirtualKeyboardInputContext *self) {
  return self->cursorPosition();
}

//  Qt::InputMethodHints QVirtualKeyboardInputContext::inputMethodHints()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QVirtualKeyboardInputContext16inputMethodHintsEv(
    const QVirtualKeyboardInputContext *self) {
  return static_cast<int>(self->inputMethodHints().toInt());
}

//  QString QVirtualKeyboardInputContext::preeditText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK28QVirtualKeyboardInputContext11preeditTextEv(
    const QVirtualKeyboardInputContext *self) {
  return new QString(self->preeditText());
}

//  void QVirtualKeyboardInputContext::setPreeditText(const QString &text,
//      QList<QInputMethodEvent::Attribute> attributes, int replaceFrom, int
//      replaceLength)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext14setPreeditTextERK7QString5QListIN17QInputMethodEvent9AttributeEEii(
    QVirtualKeyboardInputContext *self,
    const QString *text,
    const QList<QInputMethodEvent::Attribute> *attributes,
    int replaceFrom,
    int replaceLength) {
  self->setPreeditText(*text, *attributes, replaceFrom, replaceLength);
}

//  QList<QInputMethodEvent::Attribute>
//      QVirtualKeyboardInputContext::preeditTextAttributes() const
extern "C" Q_DECL_EXPORT
QList<QInputMethodEvent::Attribute> *ritual_ZNK28QVirtualKeyboardInputContext21preeditTextAttributesEv(
    const QVirtualKeyboardInputContext *self) {
  return new QList<QInputMethodEvent::Attribute>(
      self->preeditTextAttributes());
}

//  QString QVirtualKeyboardInputContext::surroundingText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK28QVirtualKeyboardInputContext15surroundingTextEv(
    const QVirtualKeyboardInputContext *self) {
  return new QString(self->surroundingText());
}

//  QString QVirtualKeyboardInputContext::selectedText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK28QVirtualKeyboardInputContext12selectedTextEv(
    const QVirtualKeyboardInputContext *self) {
  return new QString(self->selectedText());
}

//  QRectF QVirtualKeyboardInputContext::anchorRectangle() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK28QVirtualKeyboardInputContext15anchorRectangleEv(
    const QVirtualKeyboardInputContext *self) {
  return new QRectF(self->anchorRectangle());
}

//  QRectF QVirtualKeyboardInputContext::cursorRectangle() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK28QVirtualKeyboardInputContext15cursorRectangleEv(
    const QVirtualKeyboardInputContext *self) {
  return new QRectF(self->cursorRectangle());
}

//  bool QVirtualKeyboardInputContext::isAnimating() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QVirtualKeyboardInputContext11isAnimatingEv(
    const QVirtualKeyboardInputContext *self) {
  return self->isAnimating();
}

//  void QVirtualKeyboardInputContext::setAnimating(bool isAnimating)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext12setAnimatingEb(
    QVirtualKeyboardInputContext *self,
    bool isAnimating) {
  self->setAnimating(isAnimating);
}

//  QString QVirtualKeyboardInputContext::locale() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK28QVirtualKeyboardInputContext6localeEv(
    const QVirtualKeyboardInputContext *self) {
  return new QString(self->locale());
}

//  QObject *QVirtualKeyboardInputContext::inputItem() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK28QVirtualKeyboardInputContext9inputItemEv(
    const QVirtualKeyboardInputContext *self) {
  return self->inputItem();
}

//  QVirtualKeyboardInputEngine *QVirtualKeyboardInputContext::inputEngine()
//      const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputEngine *ritual_ZNK28QVirtualKeyboardInputContext11inputEngineEv(
    const QVirtualKeyboardInputContext *self) {
  return self->inputEngine();
}

//  bool QVirtualKeyboardInputContext::isSelectionControlVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QVirtualKeyboardInputContext25isSelectionControlVisibleEv(
    const QVirtualKeyboardInputContext *self) {
  return self->isSelectionControlVisible();
}

//  bool QVirtualKeyboardInputContext::anchorRectIntersectsClipRect() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QVirtualKeyboardInputContext28anchorRectIntersectsClipRectEv(
    const QVirtualKeyboardInputContext *self) {
  return self->anchorRectIntersectsClipRect();
}

//  bool QVirtualKeyboardInputContext::cursorRectIntersectsClipRect() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QVirtualKeyboardInputContext28cursorRectIntersectsClipRectEv(
    const QVirtualKeyboardInputContext *self) {
  return self->cursorRectIntersectsClipRect();
}

//  QVirtualKeyboardInputContextPrivate *QVirtualKeyboardInputContext::priv()
//      const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContextPrivate *ritual_ZNK28QVirtualKeyboardInputContext4privEv(
    const QVirtualKeyboardInputContext *self) {
  return self->priv();
}

//  QVirtualKeyboardObserver
//      *QVirtualKeyboardInputContext::keyboardObserver() const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardObserver *ritual_ZNK28QVirtualKeyboardInputContext16keyboardObserverEv(
    const QVirtualKeyboardInputContext *self) {
  return self->keyboardObserver();
}

//  void QVirtualKeyboardInputContext::sendKeyClick(int key, const QString
//      &text, int modifiers)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext12sendKeyClickEiRK7QStringi(
    QVirtualKeyboardInputContext *self,
    int key,
    const QString *text,
    int modifiers) {
  self->sendKeyClick(key, *text, modifiers);
}

//  void QVirtualKeyboardInputContext::commit()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext6commitEv(
    QVirtualKeyboardInputContext *self) {
  self->commit();
}

//  void QVirtualKeyboardInputContext::commit(const QString &text, int
//      replaceFrom, int replaceLength)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext6commitERK7QStringii(
    QVirtualKeyboardInputContext *self,
    const QString *text,
    int replaceFrom,
    int replaceLength) {
  self->commit(*text, replaceFrom, replaceLength);
}

//  void QVirtualKeyboardInputContext::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext5clearEv(
    QVirtualKeyboardInputContext *self) {
  self->clear();
}

//  void QVirtualKeyboardInputContext::setSelectionOnFocusObject(const
//      QPointF &anchorPos, const QPointF &cursorPos)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext25setSelectionOnFocusObjectERK7QPointFS2_(
    QVirtualKeyboardInputContext *self,
    const QPointF *anchorPos,
    const QPointF *cursorPos) {
  self->setSelectionOnFocusObject(*anchorPos, *cursorPos);
}

//  void QVirtualKeyboardInputContext::preeditTextChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext18preeditTextChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->preeditTextChanged();
}

//  void QVirtualKeyboardInputContext::inputMethodHintsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext23inputMethodHintsChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->inputMethodHintsChanged();
}

//  void QVirtualKeyboardInputContext::surroundingTextChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext22surroundingTextChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->surroundingTextChanged();
}

//  void QVirtualKeyboardInputContext::selectedTextChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext19selectedTextChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->selectedTextChanged();
}

//  void QVirtualKeyboardInputContext::anchorPositionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext21anchorPositionChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->anchorPositionChanged();
}

//  void QVirtualKeyboardInputContext::cursorPositionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext21cursorPositionChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->cursorPositionChanged();
}

//  void QVirtualKeyboardInputContext::anchorRectangleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext22anchorRectangleChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->anchorRectangleChanged();
}

//  void QVirtualKeyboardInputContext::cursorRectangleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext22cursorRectangleChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->cursorRectangleChanged();
}

//  void QVirtualKeyboardInputContext::shiftActiveChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext18shiftActiveChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->shiftActiveChanged();
}

//  void QVirtualKeyboardInputContext::capsLockActiveChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext21capsLockActiveChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->capsLockActiveChanged();
}

//  void QVirtualKeyboardInputContext::uppercaseChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext16uppercaseChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->uppercaseChanged();
}

//  void QVirtualKeyboardInputContext::animatingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext16animatingChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->animatingChanged();
}

//  void QVirtualKeyboardInputContext::localeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext13localeChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->localeChanged();
}

//  void QVirtualKeyboardInputContext::inputItemChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext16inputItemChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->inputItemChanged();
}

//  void QVirtualKeyboardInputContext::selectionControlVisibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext30selectionControlVisibleChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->selectionControlVisibleChanged();
}

//  void QVirtualKeyboardInputContext::anchorRectIntersectsClipRectChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext35anchorRectIntersectsClipRectChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->anchorRectIntersectsClipRectChanged();
}

//  void QVirtualKeyboardInputContext::cursorRectIntersectsClipRectChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QVirtualKeyboardInputContext35cursorRectIntersectsClipRectChangedEv(
    QVirtualKeyboardInputContext *self) {
  self->cursorRectIntersectsClipRectChanged();
}

//  a Python function taken by a CuteQVirtualKeyboardInputContext, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVirtualKeyboardInputContext(
    QVirtualKeyboardInputContext *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVirtualKeyboardInputContext *>(self)->take(key, call);
}

//  the method list moc wrote for QVirtualKeyboardInputContext, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVirtualKeyboardInputContext() {
  return &QVirtualKeyboardInputContext::staticMetaObject;
}

//  a QList<QInputMethodEvent::Attribute> a ritual of
//      QVirtualKeyboardInputContext gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVirtualKeyboardInputContext__QList_QInputMethodEvent_Attribute(
    QList<QInputMethodEvent::Attribute> *self) {
  delete self;
}
