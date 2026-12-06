//  Written by dev_tooling.RitualGenerator from the records of QtVirtualKeybo
//  ard/6.12.0/QtVirtualKeyboard/private/platforminputcontext_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/platforminputcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qlocale.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QtVirtualKeyboard::PlatformInputContext that Python can take functions over in. Every QtVirtualKeyboard::PlatformInputContext
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQtVirtualKeyboard_PlatformInputContextCall0)(const void *, int *);
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall1)(const void *, int *);
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall2)(const void *, int *);
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall3)(const void *, int, int *);
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall4)(const void *, int, int, int *);
typedef const QRectF * (*CuteQtVirtualKeyboard_PlatformInputContextCall5)(const void *, int *);
typedef bool (*CuteQtVirtualKeyboard_PlatformInputContextCall6)(const void *, int *);
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall7)(const void *, int *);
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall8)(const void *, int *);
typedef bool (*CuteQtVirtualKeyboard_PlatformInputContextCall9)(const void *, int *);
typedef const QLocale * (*CuteQtVirtualKeyboard_PlatformInputContextCall10)(const void *, int *);
typedef int (*CuteQtVirtualKeyboard_PlatformInputContextCall11)(const void *, int *);
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall12)(const void *, QObject *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtVirtualKeyboard_PlatformInputContextCall13)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtVirtualKeyboard_PlatformInputContextCall14)(const void *, int, int *);
typedef bool (*CuteQtVirtualKeyboard_PlatformInputContextCall15)(const void *, const QEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtVirtualKeyboard_PlatformInputContextCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall17)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall18)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_PlatformInputContextCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtVirtualKeyboard_PlatformInputContext : public QtVirtualKeyboard::PlatformInputContext {
public:
  using QtVirtualKeyboard::PlatformInputContext::PlatformInputContext;
  void *taken[22] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK21QPlatformInputContext7isValidEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformInputContext5resetEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformInputContext6commitEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformInputContext6updateE6QFlagsIN2Qt16InputMethodQueryEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformInputContext12invokeActionEN12QInputMethod6ActionEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformInputContext12keyboardRectEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformInputContext11isAnimatingEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformInputContext14showInputPanelEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformInputContext14hideInputPanelEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformInputContext19isInputPanelVisibleEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformInputContext6localeEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformInputContext14inputDirectionEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformInputContext14setFocusObjectEP7QObject")) {
      taken[12] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK21QPlatformInputContext13hasCapabilityENS_10CapabilityE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformInputContext11filterEventEPK6QEvent")) {
      taken[15] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QtVirtualKeyboard::PlatformInputContext::isValid() const
  bool isValid() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall0 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QtVirtualKeyboard::PlatformInputContext::isValid();
  }

  //  void QtVirtualKeyboard::PlatformInputContext::reset()
  void reset() override {
    if (taken[1]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall1 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QtVirtualKeyboard::PlatformInputContext::reset();
  }

  //  void QtVirtualKeyboard::PlatformInputContext::commit()
  void commit() override {
    if (taken[2]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall2 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QtVirtualKeyboard::PlatformInputContext::commit();
  }

  //  void QtVirtualKeyboard::PlatformInputContext::update(Qt::InputMethodQ
  //      ueries queries)
  void update(Qt::InputMethodQueries queries) override {
    if (taken[3]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall3 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall3>(taken[3]);
      call(this, static_cast<int>(queries.toInt()), &handled);
      if (handled) return;
    }
    QtVirtualKeyboard::PlatformInputContext::update(queries);
  }

  //  void QtVirtualKeyboard::PlatformInputContext::invokeAction(QInputMeth
  //      od::Action action, int cursorPosition)
  void invokeAction(
      QInputMethod::Action action,
      int cursorPosition) override {
    if (taken[4]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall4 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall4>(taken[4]);
      call(this, static_cast<int>(action), cursorPosition, &handled);
      if (handled) return;
    }
    QtVirtualKeyboard::PlatformInputContext::invokeAction(action, cursorPosition);
  }

  //  QRectF QtVirtualKeyboard::PlatformInputContext::keyboardRect() const
  QRectF keyboardRect() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall5 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall5>(taken[5]);
      const QRectF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QtVirtualKeyboard::PlatformInputContext::keyboardRect();
  }

  //  bool QtVirtualKeyboard::PlatformInputContext::isAnimating() const
  bool isAnimating() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall6 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QtVirtualKeyboard::PlatformInputContext::isAnimating();
  }

  //  void QtVirtualKeyboard::PlatformInputContext::showInputPanel()
  void showInputPanel() override {
    if (taken[7]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall7 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QtVirtualKeyboard::PlatformInputContext::showInputPanel();
  }

  //  void QtVirtualKeyboard::PlatformInputContext::hideInputPanel()
  void hideInputPanel() override {
    if (taken[8]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall8 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QtVirtualKeyboard::PlatformInputContext::hideInputPanel();
  }

  //  bool QtVirtualKeyboard::PlatformInputContext::isInputPanelVisible()
  //      const
  bool isInputPanelVisible() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall9 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall9>(taken[9]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QtVirtualKeyboard::PlatformInputContext::isInputPanelVisible();
  }

  //  QLocale QtVirtualKeyboard::PlatformInputContext::locale() const
  QLocale locale() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall10 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall10>(taken[10]);
      const QLocale * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QtVirtualKeyboard::PlatformInputContext::locale();
  }

  //  Qt::LayoutDirection
  //      QtVirtualKeyboard::PlatformInputContext::inputDirection() const
  Qt::LayoutDirection inputDirection() const override {
    if (taken[11]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall11 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall11>(taken[11]);
      int given = call(this, &handled);
      if (handled) return static_cast<Qt::LayoutDirection>(given);
    }
    return QtVirtualKeyboard::PlatformInputContext::inputDirection();
  }

  //  void QtVirtualKeyboard::PlatformInputContext::setFocusObject(QObject
  //      *object)
  void setFocusObject(QObject *object) override {
    if (taken[12]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall12 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall12>(taken[12]);
      call(this, object, &handled);
      if (handled) return;
    }
    QtVirtualKeyboard::PlatformInputContext::setFocusObject(object);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QtVirtualKeyboard::PlatformInputContext::eventFilter(QObject
  //      *object, QEvent *event)
  bool eventFilter(QObject *object, QEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall13 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall13>(taken[13]);
      bool given = call(this, object, event, &handled);
      if (handled) return given;
    }
    return QtVirtualKeyboard::PlatformInputContext::eventFilter(object, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  bool QPlatformInputContext::hasCapability(Capability capability)
  //      const
  bool hasCapability(
      QPlatformInputContext::Capability capability) const override {
    if (taken[14]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall14 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall14>(taken[14]);
      bool given = call(this, static_cast<int>(capability), &handled);
      if (handled) return given;
    }
    return QPlatformInputContext::hasCapability(capability);
  }

  //  bool QPlatformInputContext::filterEvent(const QEvent *event)
  bool filterEvent(const QEvent *event) override {
    if (taken[15]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall15 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall15>(taken[15]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QPlatformInputContext::filterEvent(event);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[16]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall16 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall16>(taken[16]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[17]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall17 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall17>(taken[17]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[18]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall18 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall18>(taken[18]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[19]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall19 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall19>(taken[19]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall20 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall20>(taken[20]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int handled = 0;
      CuteQtVirtualKeyboard_PlatformInputContextCall21 call = reinterpret_cast<CuteQtVirtualKeyboard_PlatformInputContextCall21>(taken[21]);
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
    return cuteClassMeta ? cuteClassMeta : QtVirtualKeyboard::PlatformInputContext::metaObject();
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
    return QtVirtualKeyboard::PlatformInputContext::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QtVirtualKeyboard::PlatformInputContext::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QtVirtualKeyboard20PlatformInputContext10metaObjectEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->metaObject();
}

//  void *QtVirtualKeyboard::PlatformInputContext::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QtVirtualKeyboard20PlatformInputContext11qt_metacastEPKc(
    QtVirtualKeyboard::PlatformInputContext *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      QtVirtualKeyboard::PlatformInputContext::qt_metacall(QMetaObject::Cal
//      l a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QtVirtualKeyboard20PlatformInputContext11qt_metacallEN11QMetaObject4CallEiPPv(
    QtVirtualKeyboard::PlatformInputContext *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QtVirtualKeyboard::PlatformInputContext::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QtVirtualKeyboard20PlatformInputContext2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QtVirtualKeyboard::PlatformInputContext::tr(s, c, n));
}

//  QtVirtualKeyboard::PlatformInputContext::PlatformInputContext()
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::PlatformInputContext *ritual_ZN17QtVirtualKeyboard20PlatformInputContextC1Ev() {
  return new CuteQtVirtualKeyboard_PlatformInputContext();
}

//  QtVirtualKeyboard::PlatformInputContext::~PlatformInputContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContextD1Ev(
    QtVirtualKeyboard::PlatformInputContext *self) {
  delete self;
}

//  bool QtVirtualKeyboard::PlatformInputContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QtVirtualKeyboard20PlatformInputContext7isValidEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->isValid();
}

//  void QtVirtualKeyboard::PlatformInputContext::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext5resetEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->reset();
}

//  void QtVirtualKeyboard::PlatformInputContext::commit()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext6commitEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->commit();
}

//  void
//      QtVirtualKeyboard::PlatformInputContext::update(Qt::InputMethodQuerie
//      s queries)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext6updateE6QFlagsIN2Qt16InputMethodQueryEE(
    QtVirtualKeyboard::PlatformInputContext *self,
    int queries) {
  self->update(QFlags<Qt::InputMethodQuery>::fromInt(queries));
}

//  void QtVirtualKeyboard::PlatformInputContext::invokeAction(QInputMethod::
//      Action action, int cursorPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext12invokeActionEN12QInputMethod6ActionEi(
    QtVirtualKeyboard::PlatformInputContext *self,
    QInputMethod::Action action,
    int cursorPosition) {
  self->invokeAction(action, cursorPosition);
}

//  QRectF QtVirtualKeyboard::PlatformInputContext::keyboardRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK17QtVirtualKeyboard20PlatformInputContext12keyboardRectEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return new QRectF(self->keyboardRect());
}

//  bool QtVirtualKeyboard::PlatformInputContext::isAnimating() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QtVirtualKeyboard20PlatformInputContext11isAnimatingEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->isAnimating();
}

//  void QtVirtualKeyboard::PlatformInputContext::showInputPanel()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext14showInputPanelEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->showInputPanel();
}

//  void QtVirtualKeyboard::PlatformInputContext::hideInputPanel()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext14hideInputPanelEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->hideInputPanel();
}

//  bool QtVirtualKeyboard::PlatformInputContext::isInputPanelVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QtVirtualKeyboard20PlatformInputContext19isInputPanelVisibleEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->isInputPanelVisible();
}

//  QLocale QtVirtualKeyboard::PlatformInputContext::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK17QtVirtualKeyboard20PlatformInputContext6localeEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return new QLocale(self->locale());
}

//  void QtVirtualKeyboard::PlatformInputContext::setLocale(QLocale locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext9setLocaleE7QLocale(
    QtVirtualKeyboard::PlatformInputContext *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  Qt::LayoutDirection
//      QtVirtualKeyboard::PlatformInputContext::inputDirection() const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZNK17QtVirtualKeyboard20PlatformInputContext14inputDirectionEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->inputDirection();
}

//  void QtVirtualKeyboard::PlatformInputContext::setInputDirection(Qt::Layou
//      tDirection direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext17setInputDirectionEN2Qt15LayoutDirectionE(
    QtVirtualKeyboard::PlatformInputContext *self,
    Qt::LayoutDirection direction) {
  self->setInputDirection(direction);
}

//  QObject *QtVirtualKeyboard::PlatformInputContext::focusObject()
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QtVirtualKeyboard20PlatformInputContext11focusObjectEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return self->focusObject();
}

//  void QtVirtualKeyboard::PlatformInputContext::setFocusObject(QObject
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext14setFocusObjectEP7QObject(
    QtVirtualKeyboard::PlatformInputContext *self,
    QObject *object) {
  self->setFocusObject(object);
}

//  QVirtualKeyboardInputContext
//      *QtVirtualKeyboard::PlatformInputContext::inputContext() const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContext *ritual_ZNK17QtVirtualKeyboard20PlatformInputContext12inputContextEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->inputContext();
}

//  bool QtVirtualKeyboard::PlatformInputContext::eventFilter(QObject
//      *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QtVirtualKeyboard20PlatformInputContext11eventFilterEP7QObjectP6QEvent(
    QtVirtualKeyboard::PlatformInputContext *self,
    QObject *object,
    QEvent *event) {
  return self->eventFilter(object, event);
}

//  void QtVirtualKeyboard::PlatformInputContext::focusObjectChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext18focusObjectChangedEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->focusObjectChanged();
}

//  void QtVirtualKeyboard::PlatformInputContext::sendEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext9sendEventEP6QEvent(
    QtVirtualKeyboard::PlatformInputContext *self,
    QEvent *event) {
  self->sendEvent(event);
}

//  void QtVirtualKeyboard::PlatformInputContext::sendKeyEvent(QKeyEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext12sendKeyEventEP9QKeyEvent(
    QtVirtualKeyboard::PlatformInputContext *self,
    QKeyEvent *event) {
  self->sendKeyEvent(event);
}

//  QVariant QtVirtualKeyboard::PlatformInputContext::inputMethodQuery(Qt::In
//      putMethodQuery query)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN17QtVirtualKeyboard20PlatformInputContext16inputMethodQueryEN2Qt16InputMethodQueryE(
    QtVirtualKeyboard::PlatformInputContext *self,
    Qt::InputMethodQuery query) {
  return new QVariant(self->inputMethodQuery(query));
}

//  void QtVirtualKeyboard::PlatformInputContext::setInputContext(QVirtualKey
//      boardInputContext *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext15setInputContextEP28QVirtualKeyboardInputContext(
    QtVirtualKeyboard::PlatformInputContext *self,
    QVirtualKeyboardInputContext *context) {
  self->setInputContext(context);
}

//  bool QtVirtualKeyboard::PlatformInputContext::evaluateInputPanelVisible()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QtVirtualKeyboard20PlatformInputContext25evaluateInputPanelVisibleEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->evaluateInputPanelVisible();
}

//  void QtVirtualKeyboard::PlatformInputContext::keyboardRectangleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext24keyboardRectangleChangedEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->keyboardRectangleChanged();
}

//  void QtVirtualKeyboard::PlatformInputContext::updateInputPanelVisible()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard20PlatformInputContext23updateInputPanelVisibleEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->updateInputPanelVisible();
}

//  a Python function taken by a CuteQtVirtualKeyboard_PlatformInputContext,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtVirtualKeyboard_PlatformInputContext(
    QtVirtualKeyboard::PlatformInputContext *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtVirtualKeyboard_PlatformInputContext *>(self)->take(key, call);
}

//  the method list moc wrote for QtVirtualKeyboard::PlatformInputContext,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtVirtualKeyboard_PlatformInputContext() {
  return &QtVirtualKeyboard::PlatformInputContext::staticMetaObject;
}

//  bool QtVirtualKeyboard::PlatformInputContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QtVirtualKeyboard20PlatformInputContext7isValidEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->QtVirtualKeyboard::PlatformInputContext::isValid();
}

//  void QtVirtualKeyboard::PlatformInputContext::reset()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QtVirtualKeyboard20PlatformInputContext5resetEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->QtVirtualKeyboard::PlatformInputContext::reset();
}

//  void QtVirtualKeyboard::PlatformInputContext::commit()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QtVirtualKeyboard20PlatformInputContext6commitEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->QtVirtualKeyboard::PlatformInputContext::commit();
}

//  void
//      QtVirtualKeyboard::PlatformInputContext::update(Qt::InputMethodQuerie
//      s queries)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QtVirtualKeyboard20PlatformInputContext6updateE6QFlagsIN2Qt16InputMethodQueryEE(
    QtVirtualKeyboard::PlatformInputContext *self,
    int queries) {
  self->QtVirtualKeyboard::PlatformInputContext::update(
      QFlags<Qt::InputMethodQuery>::fromInt(queries));
}

//  void QtVirtualKeyboard::PlatformInputContext::invokeAction(QInputMethod::
//      Action action, int cursorPosition)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QtVirtualKeyboard20PlatformInputContext12invokeActionEN12QInputMethod6ActionEi(
    QtVirtualKeyboard::PlatformInputContext *self,
    QInputMethod::Action action,
    int cursorPosition) {
  self->QtVirtualKeyboard::PlatformInputContext::invokeAction(
      action,
      cursorPosition);
}

//  QRectF QtVirtualKeyboard::PlatformInputContext::keyboardRect() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK17QtVirtualKeyboard20PlatformInputContext12keyboardRectEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return new QRectF(
      self->QtVirtualKeyboard::PlatformInputContext::keyboardRect());
}

//  bool QtVirtualKeyboard::PlatformInputContext::isAnimating() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QtVirtualKeyboard20PlatformInputContext11isAnimatingEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->QtVirtualKeyboard::PlatformInputContext::isAnimating();
}

//  void QtVirtualKeyboard::PlatformInputContext::showInputPanel()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QtVirtualKeyboard20PlatformInputContext14showInputPanelEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->QtVirtualKeyboard::PlatformInputContext::showInputPanel();
}

//  void QtVirtualKeyboard::PlatformInputContext::hideInputPanel()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QtVirtualKeyboard20PlatformInputContext14hideInputPanelEv(
    QtVirtualKeyboard::PlatformInputContext *self) {
  self->QtVirtualKeyboard::PlatformInputContext::hideInputPanel();
}

//  bool QtVirtualKeyboard::PlatformInputContext::isInputPanelVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QtVirtualKeyboard20PlatformInputContext19isInputPanelVisibleEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->QtVirtualKeyboard::PlatformInputContext::isInputPanelVisible();
}

//  QLocale QtVirtualKeyboard::PlatformInputContext::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_own_ZNK17QtVirtualKeyboard20PlatformInputContext6localeEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return new QLocale(
      self->QtVirtualKeyboard::PlatformInputContext::locale());
}

//  Qt::LayoutDirection
//      QtVirtualKeyboard::PlatformInputContext::inputDirection() const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_own_ZNK17QtVirtualKeyboard20PlatformInputContext14inputDirectionEv(
    const QtVirtualKeyboard::PlatformInputContext *self) {
  return self->QtVirtualKeyboard::PlatformInputContext::inputDirection();
}

//  void QtVirtualKeyboard::PlatformInputContext::setFocusObject(QObject
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QtVirtualKeyboard20PlatformInputContext14setFocusObjectEP7QObject(
    QtVirtualKeyboard::PlatformInputContext *self,
    QObject *object) {
  self->QtVirtualKeyboard::PlatformInputContext::setFocusObject(object);
}

//  bool QtVirtualKeyboard::PlatformInputContext::eventFilter(QObject
//      *object, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QtVirtualKeyboard20PlatformInputContext11eventFilterEP7QObjectP6QEvent(
    QtVirtualKeyboard::PlatformInputContext *self,
    QObject *object,
    QEvent *event) {
  return self->QtVirtualKeyboard::PlatformInputContext::eventFilter(
      object,
      event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QLocale
//      QtVirtualKeyboard::PlatformInputContext::m_locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_17QtVirtualKeyboard20PlatformInputContext8m_locale(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return &self->m_locale;
}

//  writes the data member QLocale
//      QtVirtualKeyboard::PlatformInputContext::m_locale
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20PlatformInputContext8m_locale(
    QtVirtualKeyboard::PlatformInputContext *self,
    const QLocale *value) {
  self->m_locale = *value;
}

//  reads the data member Qt::LayoutDirection
//      QtVirtualKeyboard::PlatformInputContext::m_inputDirection
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_get_17QtVirtualKeyboard20PlatformInputContext16m_inputDirection(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return self->m_inputDirection;
}

//  writes the data member Qt::LayoutDirection
//      QtVirtualKeyboard::PlatformInputContext::m_inputDirection
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20PlatformInputContext16m_inputDirection(
    QtVirtualKeyboard::PlatformInputContext *self,
    Qt::LayoutDirection value) {
  self->m_inputDirection = value;
}

//  reads the data member QEvent *
//      QtVirtualKeyboard::PlatformInputContext::m_filterEvent
extern "C" Q_DECL_EXPORT
QEvent *ritual_get_17QtVirtualKeyboard20PlatformInputContext13m_filterEvent(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return self->m_filterEvent;
}

//  writes the data member QEvent *
//      QtVirtualKeyboard::PlatformInputContext::m_filterEvent
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20PlatformInputContext13m_filterEvent(
    QtVirtualKeyboard::PlatformInputContext *self,
    QEvent *value) {
  self->m_filterEvent = value;
}

//  reads the data member bool
//      QtVirtualKeyboard::PlatformInputContext::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_17QtVirtualKeyboard20PlatformInputContext9m_visible(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return self->m_visible;
}

//  writes the data member bool
//      QtVirtualKeyboard::PlatformInputContext::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20PlatformInputContext9m_visible(
    QtVirtualKeyboard::PlatformInputContext *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member bool
//      QtVirtualKeyboard::PlatformInputContext::m_desktopModeDisabled
extern "C" Q_DECL_EXPORT
bool ritual_get_17QtVirtualKeyboard20PlatformInputContext21m_desktopModeDisabled(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return self->m_desktopModeDisabled;
}

//  writes the data member bool
//      QtVirtualKeyboard::PlatformInputContext::m_desktopModeDisabled
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20PlatformInputContext21m_desktopModeDisabled(
    QtVirtualKeyboard::PlatformInputContext *self,
    bool value) {
  self->m_desktopModeDisabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtVirtualKeyboard/qvirtualkeyboardinputcontext.h>
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/abstractinputpanel_p.h>
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/desktopinputselectioncontrol_p.h>
#include <QtCore/qobject.h>

//  reads the data member QPointer<QVirtualKeyboardInputContext>
//      QtVirtualKeyboard::PlatformInputContext::m_inputContext
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContext *ritual_get_17QtVirtualKeyboard20PlatformInputContext14m_inputContext(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return (self->m_inputContext).data();
}

//  writes the data member QPointer<QVirtualKeyboardInputContext>
//      QtVirtualKeyboard::PlatformInputContext::m_inputContext
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20PlatformInputContext14m_inputContext(
    QtVirtualKeyboard::PlatformInputContext *self,
    QVirtualKeyboardInputContext *value) {
  self->m_inputContext = QPointer<QVirtualKeyboardInputContext>(value);
}

//  reads the data member QPointer<AbstractInputPanel>
//      QtVirtualKeyboard::PlatformInputContext::m_inputPanel
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::AbstractInputPanel *ritual_get_17QtVirtualKeyboard20PlatformInputContext12m_inputPanel(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return (self->m_inputPanel).data();
}

//  writes the data member QPointer<AbstractInputPanel>
//      QtVirtualKeyboard::PlatformInputContext::m_inputPanel
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20PlatformInputContext12m_inputPanel(
    QtVirtualKeyboard::PlatformInputContext *self,
    QtVirtualKeyboard::AbstractInputPanel *value) {
  self->m_inputPanel = QPointer<QtVirtualKeyboard::AbstractInputPanel>(value);
}

//  reads the data member QPointer<DesktopInputSelectionControl>
//      QtVirtualKeyboard::PlatformInputContext::m_selectionControl
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::DesktopInputSelectionControl *ritual_get_17QtVirtualKeyboard20PlatformInputContext18m_selectionControl(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return (self->m_selectionControl).data();
}

//  writes the data member QPointer<DesktopInputSelectionControl>
//      QtVirtualKeyboard::PlatformInputContext::m_selectionControl
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20PlatformInputContext18m_selectionControl(
    QtVirtualKeyboard::PlatformInputContext *self,
    QtVirtualKeyboard::DesktopInputSelectionControl *value) {
  self->m_selectionControl = QPointer<QtVirtualKeyboard::DesktopInputSelectionControl>(value);
}

//  reads the data member QPointer<QObject>
//      QtVirtualKeyboard::PlatformInputContext::m_focusObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_17QtVirtualKeyboard20PlatformInputContext13m_focusObject(
    QtVirtualKeyboard::PlatformInputContext *self) {
  return (self->m_focusObject).data();
}

//  writes the data member QPointer<QObject>
//      QtVirtualKeyboard::PlatformInputContext::m_focusObject
extern "C" Q_DECL_EXPORT
void ritual_set_17QtVirtualKeyboard20PlatformInputContext13m_focusObject(
    QtVirtualKeyboard::PlatformInputContext *self,
    QObject *value) {
  self->m_focusObject = QPointer<QObject>(value);
}
