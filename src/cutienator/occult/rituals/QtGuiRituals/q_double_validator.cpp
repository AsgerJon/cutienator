//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qvalidator.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_VALIDATOR)
#include <QtGui/qvalidator.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDoubleValidator that Python can take functions over in. Every QDoubleValidator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_VALIDATOR)
typedef int (*CuteQDoubleValidatorCall0)(const void *, QString *, int *, int *);
#endif  // !defined(QT_NO_VALIDATOR)
#if !defined(QT_NO_VALIDATOR)
typedef void (*CuteQDoubleValidatorCall1)(const void *, QString *, int *);
#endif  // !defined(QT_NO_VALIDATOR)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDoubleValidatorCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDoubleValidatorCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDoubleValidatorCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDoubleValidatorCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDoubleValidatorCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDoubleValidatorCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDoubleValidatorCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDoubleValidator : public QDoubleValidator {
public:
  using QDoubleValidator::QDoubleValidator;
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
  //  QValidator::State QDoubleValidator::validate(QString &a0, int &a1)
  //      const
  QValidator::State validate(QString &a0, int &a1) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQDoubleValidatorCall0 call = reinterpret_cast<CuteQDoubleValidatorCall0>(taken[0]);
      int given = call(this, &a0, &a1, &handled);
      if (handled) return static_cast<QValidator::State>(given);
    }
    return QDoubleValidator::validate(a0, a1);
  }
#endif  // !defined(QT_NO_VALIDATOR)

#if !defined(QT_NO_VALIDATOR)
  //  void QDoubleValidator::fixup(QString &input) const
  void fixup(QString &input) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQDoubleValidatorCall1 call = reinterpret_cast<CuteQDoubleValidatorCall1>(taken[1]);
      call(this, &input, &handled);
      if (handled) return;
    }
    QDoubleValidator::fixup(input);
  }
#endif  // !defined(QT_NO_VALIDATOR)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDoubleValidatorCall2 call = reinterpret_cast<CuteQDoubleValidatorCall2>(taken[2]);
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
      CuteQDoubleValidatorCall3 call = reinterpret_cast<CuteQDoubleValidatorCall3>(taken[3]);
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
      CuteQDoubleValidatorCall4 call = reinterpret_cast<CuteQDoubleValidatorCall4>(taken[4]);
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
      CuteQDoubleValidatorCall5 call = reinterpret_cast<CuteQDoubleValidatorCall5>(taken[5]);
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
      CuteQDoubleValidatorCall6 call = reinterpret_cast<CuteQDoubleValidatorCall6>(taken[6]);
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
      CuteQDoubleValidatorCall7 call = reinterpret_cast<CuteQDoubleValidatorCall7>(taken[7]);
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
      CuteQDoubleValidatorCall8 call = reinterpret_cast<CuteQDoubleValidatorCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QDoubleValidator::metaObject();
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
    return QDoubleValidator::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDoubleValidator::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QDoubleValidator10metaObjectEv(
    const QDoubleValidator *self) {
  return self->metaObject();
}

//  void *QDoubleValidator::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QDoubleValidator11qt_metacastEPKc(
    QDoubleValidator *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDoubleValidator::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QDoubleValidator11qt_metacallEN11QMetaObject4CallEiPPv(
    QDoubleValidator *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDoubleValidator::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QDoubleValidator2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDoubleValidator::tr(s, c, n));
}

//  QDoubleValidator::QDoubleValidator(QObject *parent)
extern "C" Q_DECL_EXPORT
QDoubleValidator *ritual_ZN16QDoubleValidatorC1EP7QObject(QObject *parent) {
  return new CuteQDoubleValidator(parent);
}

//  QDoubleValidator::QDoubleValidator(double bottom, double top, int
//      decimals, QObject *parent)
extern "C" Q_DECL_EXPORT
QDoubleValidator *ritual_ZN16QDoubleValidatorC1EddiP7QObject(
    double bottom,
    double top,
    int decimals,
    QObject *parent) {
  return new CuteQDoubleValidator(bottom, top, decimals, parent);
}

//  QDoubleValidator::~QDoubleValidator()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidatorD1Ev(QDoubleValidator *self) {
  delete self;
}

//  QValidator::State QDoubleValidator::validate(QString &a0, int &a1) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_ZNK16QDoubleValidator8validateER7QStringRi(
    const QDoubleValidator *self,
    QString *a0,
    int *a1) {
  return self->validate(*a0, *a1);
}

//  void QDoubleValidator::fixup(QString &input) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QDoubleValidator5fixupER7QString(
    const QDoubleValidator *self,
    QString *input) {
  self->fixup(*input);
}

//  void QDoubleValidator::setRange(double bottom, double top, int decimals)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator8setRangeEddi(
    QDoubleValidator *self,
    double bottom,
    double top,
    int decimals) {
  self->setRange(bottom, top, decimals);
}

//  void QDoubleValidator::setRange(double bottom, double top)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator8setRangeEdd(
    QDoubleValidator *self,
    double bottom,
    double top) {
  self->setRange(bottom, top);
}

//  void QDoubleValidator::setBottom(double a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator9setBottomEd(
    QDoubleValidator *self,
    double a0) {
  self->setBottom(a0);
}

//  void QDoubleValidator::setTop(double a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator6setTopEd(
    QDoubleValidator *self,
    double a0) {
  self->setTop(a0);
}

//  void QDoubleValidator::setDecimals(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator11setDecimalsEi(
    QDoubleValidator *self,
    int a0) {
  self->setDecimals(a0);
}

//  void QDoubleValidator::setNotation(Notation a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator11setNotationENS_8NotationE(
    QDoubleValidator *self,
    QDoubleValidator::Notation a0) {
  self->setNotation(a0);
}

//  double QDoubleValidator::bottom() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK16QDoubleValidator6bottomEv(const QDoubleValidator *self) {
  return self->bottom();
}

//  double QDoubleValidator::top() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK16QDoubleValidator3topEv(const QDoubleValidator *self) {
  return self->top();
}

//  int QDoubleValidator::decimals() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QDoubleValidator8decimalsEv(const QDoubleValidator *self) {
  return self->decimals();
}

//  Notation QDoubleValidator::notation() const
extern "C" Q_DECL_EXPORT
QDoubleValidator::Notation ritual_ZNK16QDoubleValidator8notationEv(
    const QDoubleValidator *self) {
  return self->notation();
}

//  void QDoubleValidator::bottomChanged(double bottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator13bottomChangedEd(
    QDoubleValidator *self,
    double bottom) {
  self->bottomChanged(bottom);
}

//  void QDoubleValidator::topChanged(double top)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator10topChangedEd(
    QDoubleValidator *self,
    double top) {
  self->topChanged(top);
}

//  void QDoubleValidator::decimalsChanged(int decimals)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator15decimalsChangedEi(
    QDoubleValidator *self,
    int decimals) {
  self->decimalsChanged(decimals);
}

//  void QDoubleValidator::notationChanged(QDoubleValidator::Notation
//      notation)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDoubleValidator15notationChangedENS_8NotationE(
    QDoubleValidator *self,
    QDoubleValidator::Notation notation) {
  self->notationChanged(notation);
}

//  QDoubleValidatorPrivate *QDoubleValidator::d_func()
extern "C" Q_DECL_EXPORT
QDoubleValidatorPrivate *ritual_ZN16QDoubleValidator6d_funcEv(
    QDoubleValidator *self) {
  return self->d_func();
}

//  const QDoubleValidatorPrivate *QDoubleValidator::d_func() const
extern "C" Q_DECL_EXPORT
const QDoubleValidatorPrivate *ritual_ZNK16QDoubleValidator6d_funcEv(
    const QDoubleValidator *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQDoubleValidator, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDoubleValidator(
    QDoubleValidator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDoubleValidator *>(self)->take(key, call);
}

//  the method list moc wrote for QDoubleValidator, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDoubleValidator() {
  return &QDoubleValidator::staticMetaObject;
}

#endif  // !defined(QT_NO_VALIDATOR)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_VALIDATOR)

//  reads the data member double QDoubleValidator::b
extern "C" Q_DECL_EXPORT
double ritual_get_16QDoubleValidator1b(QDoubleValidator *self) {
  return self->b;
}

//  writes the data member double QDoubleValidator::b
extern "C" Q_DECL_EXPORT
void ritual_set_16QDoubleValidator1b(QDoubleValidator *self, double value) {
  self->b = value;
}

//  reads the data member double QDoubleValidator::t
extern "C" Q_DECL_EXPORT
double ritual_get_16QDoubleValidator1t(QDoubleValidator *self) {
  return self->t;
}

//  writes the data member double QDoubleValidator::t
extern "C" Q_DECL_EXPORT
void ritual_set_16QDoubleValidator1t(QDoubleValidator *self, double value) {
  self->t = value;
}

//  reads the data member int QDoubleValidator::dec
extern "C" Q_DECL_EXPORT
int ritual_get_16QDoubleValidator3dec(QDoubleValidator *self) {
  return self->dec;
}

//  writes the data member int QDoubleValidator::dec
extern "C" Q_DECL_EXPORT
void ritual_set_16QDoubleValidator3dec(QDoubleValidator *self, int value) {
  self->dec = value;
}

#endif  // !defined(QT_NO_VALIDATOR)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_VALIDATOR)

//  QValidator::State QDoubleValidator::validate(QString &a0, int &a1) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_own_ZNK16QDoubleValidator8validateER7QStringRi(
    const QDoubleValidator *self,
    QString *a0,
    int *a1) {
  return self->QDoubleValidator::validate(*a0, *a1);
}

//  void QDoubleValidator::fixup(QString &input) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK16QDoubleValidator5fixupER7QString(
    const QDoubleValidator *self,
    QString *input) {
  self->QDoubleValidator::fixup(*input);
}

#endif  // !defined(QT_NO_VALIDATOR)
