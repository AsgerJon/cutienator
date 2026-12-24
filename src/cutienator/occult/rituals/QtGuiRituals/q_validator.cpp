//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qvalidator.h, Qt 6.12.0. Changes made here are lost, save what was
//  added by hand on 2026-12-02 (see bin/dev_tooling/by_hand.txt):
//  CuteQValidator's 'validate' and 'fixup', which hand Python the text, and
//  the place of the cursor, by their addresses to change, and the
//  constructor making a CuteQValidator. Added by hand on 2026-12-14 (the
//  ledger's P2): ritual_own_ZNK10QValidator5fixupER7QString, which runs Qt's
//  own 'fixup' for a validator a program made, as 'super().fixup(text)' asks
//  for; the class file named it and no ritual file had it. Edited by hand on
//  2026-12-24 (the ledger's P288): 'CuteQValidator', 'CutePlacedQValidator',
//  'ritual_cute_placed_size_QValidator', 'ritual_cute_place_QValidator'.
#include <new>
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_VALIDATOR)
#include <QtGui/qvalidator.h>
#include <QtCore/qstring.h>
#include <QtCore/qlocale.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QValidator that Python can take functions over in. Every QValidator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQValidatorCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQValidatorCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValidatorCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValidatorCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValidatorCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValidatorCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValidatorCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  'validate' and 'fixup' take what Qt hands them to change by the
//  address of each; Python writes back what it gives.
typedef int (*CuteQValidatorCall7)(const void *, QString *, int *, int *);
typedef void (*CuteQValidatorCall8)(const void *, QString *, int *);
class CuteQValidator : public QValidator {
public:
  using QValidator::QValidator;
  void *taken[9] = {};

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
    if (!std::strcmp(key, "_ZNK10QValidator8validateER7QStringRi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QValidator5fixupER7QString")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  State QValidator::validate(QString &input, int &pos) const, Qt's
  //  abstract method: Python's 'validate' always stands here, as worktoy
  //  makes no object of a class built on QValidator without it; a call
  //  Python did not take is Invalid.
  State validate(QString &input, int &pos) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQValidatorCall7 call = reinterpret_cast<CuteQValidatorCall7>(taken[7]);
      int given = call(this, &input, &pos, &handled);
      if (handled) return State(given);
    }
    return Invalid;
  }

  //  void QValidator::fixup(QString &input) const
  void fixup(QString &input) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQValidatorCall8 call = reinterpret_cast<CuteQValidatorCall8>(taken[8]);
      call(this, &input, &handled);
      if (handled) return;
    }
    QValidator::fixup(input);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQValidatorCall0 call = reinterpret_cast<CuteQValidatorCall0>(taken[0]);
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
      CuteQValidatorCall1 call = reinterpret_cast<CuteQValidatorCall1>(taken[1]);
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
      CuteQValidatorCall2 call = reinterpret_cast<CuteQValidatorCall2>(taken[2]);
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
      CuteQValidatorCall3 call = reinterpret_cast<CuteQValidatorCall3>(taken[3]);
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
      CuteQValidatorCall4 call = reinterpret_cast<CuteQValidatorCall4>(taken[4]);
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
      CuteQValidatorCall5 call = reinterpret_cast<CuteQValidatorCall5>(taken[5]);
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
      CuteQValidatorCall6 call = reinterpret_cast<CuteQValidatorCall6>(taken[6]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QValidator::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QValidator::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QValidator::QValidator(QObject *parent), as a CuteQValidator, which
//  fills in Qt's abstract method 'validate' by Python's.
extern "C" Q_DECL_EXPORT
QValidator *ritual_ZN10QValidatorC1EP7QObject(QObject *parent) {
  return new CuteQValidator(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQValidator final : public CuteQValidator {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQValidator(CuteEnd end)
      : CuteQValidator(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQValidator() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QValidator(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQValidator));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QValidator *ritual_cute_place_QValidator(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQValidator(
      reinterpret_cast<CutePlacedQValidator::CuteEnd>(end));
}

//  const QMetaObject *QValidator::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QValidator10metaObjectEv(
    const QValidator *self) {
  return self->metaObject();
}

//  void *QValidator::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QValidator11qt_metacastEPKc(
    QValidator *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QValidator::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QValidator11qt_metacallEN11QMetaObject4CallEiPPv(
    QValidator *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QValidator::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QValidator2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QValidator::tr(s, c, n));
}

//  QValidator::~QValidator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValidatorD1Ev(QValidator *self) {
  delete self;
}

//  void QValidator::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValidator9setLocaleERK7QLocale(
    QValidator *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  QLocale QValidator::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK10QValidator6localeEv(const QValidator *self) {
  return new QLocale(self->locale());
}

//  State QValidator::validate(QString &a0, int &a1) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_ZNK10QValidator8validateER7QStringRi(
    const QValidator *self,
    QString *a0,
    int *a1) {
  return self->validate(*a0, *a1);
}

//  void QValidator::fixup(QString &a0) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QValidator5fixupER7QString(
    const QValidator *self,
    QString *a0) {
  self->fixup(*a0);
}

//  Written by hand on 2026-12-14 (the ledger's P2), in the shape
//  RitualGenerator writes for QIntValidator: Qt's own function alone, past
//  what a class of Python wrote, which 'fixup' of the cute class calls on
//  an object of the Cute++ class. Qt's own leaves the text as it is.
//  void QValidator::fixup(QString &a0) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK10QValidator5fixupER7QString(
    const QValidator *self,
    QString *a0) {
  self->QValidator::fixup(*a0);
}

//  void QValidator::changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValidator7changedEv(QValidator *self) {
  self->changed();
}



//  a Python function taken by a CuteQValidator, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QValidator(QValidator *self, const char *key, void *call) {
  return static_cast<CuteQValidator *>(self)->take(key, call);
}

//  the method list moc wrote for QValidator, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QValidator() {
  return &QValidator::staticMetaObject;
}

#endif  // !defined(QT_NO_VALIDATOR)
