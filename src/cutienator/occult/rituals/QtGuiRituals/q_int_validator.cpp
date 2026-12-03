//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qvalidator.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_VALIDATOR)
#include <QtGui/qvalidator.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QIntValidator that Python can take functions over in. Every QIntValidator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_VALIDATOR)
typedef int (*CuteQIntValidatorCall0)(const void *, QString *, int *, int *);
#endif  // !defined(QT_NO_VALIDATOR)
#if !defined(QT_NO_VALIDATOR)
typedef void (*CuteQIntValidatorCall1)(const void *, QString *, int *);
#endif  // !defined(QT_NO_VALIDATOR)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQIntValidatorCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQIntValidatorCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIntValidatorCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIntValidatorCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIntValidatorCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIntValidatorCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQIntValidatorCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQIntValidator : public QIntValidator {
public:
  using QIntValidator::QIntValidator;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_VALIDATOR)
    if (!std::strcmp(key, "_ZNK10QValidator8validateER7QStringRi")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_VALIDATOR)
#if !defined(QT_NO_VALIDATOR)
    if (!std::strcmp(key, "_ZNK10QValidator5fixupER7QString")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_VALIDATOR)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_VALIDATOR)
  //  QValidator::State QIntValidator::validate(QString &a0, int &a1) const
  QValidator::State validate(QString &a0, int &a1) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQIntValidatorCall0 call = reinterpret_cast<CuteQIntValidatorCall0>(taken[0]);
      int given = call(this, &a0, &a1, &handled);
      if (handled) return static_cast<QValidator::State>(given);
    }
    return QIntValidator::validate(a0, a1);
  }
#endif  // !defined(QT_NO_VALIDATOR)

#if !defined(QT_NO_VALIDATOR)
  //  void QIntValidator::fixup(QString &input) const
  void fixup(QString &input) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQIntValidatorCall1 call = reinterpret_cast<CuteQIntValidatorCall1>(taken[1]);
      call(this, &input, &handled);
      if (handled) return;
    }
    QIntValidator::fixup(input);
  }
#endif  // !defined(QT_NO_VALIDATOR)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQIntValidatorCall2 call = reinterpret_cast<CuteQIntValidatorCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQIntValidatorCall3 call = reinterpret_cast<CuteQIntValidatorCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQIntValidatorCall4 call = reinterpret_cast<CuteQIntValidatorCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQIntValidatorCall5 call = reinterpret_cast<CuteQIntValidatorCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQIntValidatorCall6 call = reinterpret_cast<CuteQIntValidatorCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQIntValidatorCall7 call = reinterpret_cast<CuteQIntValidatorCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQIntValidatorCall8 call = reinterpret_cast<CuteQIntValidatorCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QIntValidator::metaObject();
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
    return QIntValidator::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QIntValidator::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QIntValidator10metaObjectEv(
    const QIntValidator *self) {
  return self->metaObject();
}

//  void *QIntValidator::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QIntValidator11qt_metacastEPKc(
    QIntValidator *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QIntValidator::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QIntValidator11qt_metacallEN11QMetaObject4CallEiPPv(
    QIntValidator *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QIntValidator::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QIntValidator2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QIntValidator::tr(s, c, n));
}

//  QIntValidator::QIntValidator(QObject *parent)
extern "C" Q_DECL_EXPORT
QIntValidator *ritual_ZN13QIntValidatorC1EP7QObject(QObject *parent) {
  return new CuteQIntValidator(parent);
}

//  QIntValidator::QIntValidator(int bottom, int top, QObject *parent)
extern "C" Q_DECL_EXPORT
QIntValidator *ritual_ZN13QIntValidatorC1EiiP7QObject(
    int bottom,
    int top,
    QObject *parent) {
  return new CuteQIntValidator(bottom, top, parent);
}

//  QIntValidator::~QIntValidator()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QIntValidatorD1Ev(QIntValidator *self) {
  delete self;
}

//  QValidator::State QIntValidator::validate(QString &a0, int &a1) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_ZNK13QIntValidator8validateER7QStringRi(
    const QIntValidator *self,
    QString *a0,
    int *a1) {
  return self->validate(*a0, *a1);
}

//  void QIntValidator::fixup(QString &input) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QIntValidator5fixupER7QString(
    const QIntValidator *self,
    QString *input) {
  self->fixup(*input);
}

//  void QIntValidator::setBottom(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QIntValidator9setBottomEi(QIntValidator *self, int a0) {
  self->setBottom(a0);
}

//  void QIntValidator::setTop(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QIntValidator6setTopEi(QIntValidator *self, int a0) {
  self->setTop(a0);
}

//  void QIntValidator::setRange(int bottom, int top)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QIntValidator8setRangeEii(
    QIntValidator *self,
    int bottom,
    int top) {
  self->setRange(bottom, top);
}

//  int QIntValidator::bottom() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QIntValidator6bottomEv(const QIntValidator *self) {
  return self->bottom();
}

//  int QIntValidator::top() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QIntValidator3topEv(const QIntValidator *self) {
  return self->top();
}

//  void QIntValidator::bottomChanged(int bottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QIntValidator13bottomChangedEi(
    QIntValidator *self,
    int bottom) {
  self->bottomChanged(bottom);
}

//  void QIntValidator::topChanged(int top)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QIntValidator10topChangedEi(QIntValidator *self, int top) {
  self->topChanged(top);
}

//  a Python function taken by a CuteQIntValidator, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QIntValidator(
    QIntValidator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQIntValidator *>(self)->take(key, call);
}

//  the method list moc wrote for QIntValidator, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QIntValidator() {
  return &QIntValidator::staticMetaObject;
}

#endif  // !defined(QT_NO_VALIDATOR)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_VALIDATOR)

//  reads the data member int QIntValidator::b
extern "C" Q_DECL_EXPORT
int ritual_get_13QIntValidator1b(QIntValidator *self) {
  return self->b;
}

//  writes the data member int QIntValidator::b
extern "C" Q_DECL_EXPORT
void ritual_set_13QIntValidator1b(QIntValidator *self, int value) {
  self->b = value;
}

//  reads the data member int QIntValidator::t
extern "C" Q_DECL_EXPORT
int ritual_get_13QIntValidator1t(QIntValidator *self) {
  return self->t;
}

//  writes the data member int QIntValidator::t
extern "C" Q_DECL_EXPORT
void ritual_set_13QIntValidator1t(QIntValidator *self, int value) {
  self->t = value;
}

#endif  // !defined(QT_NO_VALIDATOR)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_VALIDATOR)

//  QValidator::State QIntValidator::validate(QString &a0, int &a1) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_own_ZNK13QIntValidator8validateER7QStringRi(
    const QIntValidator *self,
    QString *a0,
    int *a1) {
  return self->QIntValidator::validate(*a0, *a1);
}

//  void QIntValidator::fixup(QString &input) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK13QIntValidator5fixupER7QString(
    const QIntValidator *self,
    QString *input) {
  self->QIntValidator::fixup(*input);
}

#endif  // !defined(QT_NO_VALIDATOR)
