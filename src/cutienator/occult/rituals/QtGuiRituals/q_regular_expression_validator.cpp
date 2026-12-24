//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qvalidator.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQRegularExpressionValidator',
//  'CutePlacedQRegularExpressionValidator',
//  'ritual_cute_placed_size_QRegularExpressionValidator',
//  'ritual_cute_place_QRegularExpressionValidator', written by hand on
//  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_VALIDATOR)
#if QT_CONFIG(regularexpression)
#include <QtGui/qvalidator.h>
#include <QtCore/qstring.h>
#include <QtCore/qregularexpression.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QRegularExpressionValidator that Python can take functions over in. Every QRegularExpressionValidator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_VALIDATOR)
#if QT_CONFIG(regularexpression)
typedef int (*CuteQRegularExpressionValidatorCall0)(const void *, QString *, int *, int *);
#endif  // QT_CONFIG(regularexpression)
#endif  // !defined(QT_NO_VALIDATOR)
#if !defined(QT_NO_VALIDATOR)
typedef void (*CuteQRegularExpressionValidatorCall1)(const void *, QString *, int *);
#endif  // !defined(QT_NO_VALIDATOR)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRegularExpressionValidatorCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRegularExpressionValidatorCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRegularExpressionValidatorCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRegularExpressionValidatorCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRegularExpressionValidatorCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRegularExpressionValidatorCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRegularExpressionValidatorCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRegularExpressionValidator : public QRegularExpressionValidator {
public:
  using QRegularExpressionValidator::QRegularExpressionValidator;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_VALIDATOR)
#if QT_CONFIG(regularexpression)
    if (!std::strcmp(key, "_ZNK10QValidator8validateER7QStringRi")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(regularexpression)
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
#if QT_CONFIG(regularexpression)
  //  QValidator::State QRegularExpressionValidator::validate(QString
  //      &input, int &pos) const
  QValidator::State validate(QString &input, int &pos) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRegularExpressionValidatorCall0 cuteCall = reinterpret_cast<CuteQRegularExpressionValidatorCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &input, &pos, &cuteHandled);
      if (cuteHandled) return static_cast<QValidator::State>(cuteGiven);
    }
    return QRegularExpressionValidator::validate(input, pos);
  }
#endif  // QT_CONFIG(regularexpression)
#endif  // !defined(QT_NO_VALIDATOR)

#if !defined(QT_NO_VALIDATOR)
  //  void QValidator::fixup(QString &a0) const
  void fixup(QString &a0) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRegularExpressionValidatorCall1 cuteCall = reinterpret_cast<CuteQRegularExpressionValidatorCall1>(taken[1]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QValidator::fixup(a0);
  }
#endif  // !defined(QT_NO_VALIDATOR)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRegularExpressionValidatorCall2 cuteCall = reinterpret_cast<CuteQRegularExpressionValidatorCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRegularExpressionValidatorCall3 cuteCall = reinterpret_cast<CuteQRegularExpressionValidatorCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRegularExpressionValidatorCall4 cuteCall = reinterpret_cast<CuteQRegularExpressionValidatorCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRegularExpressionValidatorCall5 cuteCall = reinterpret_cast<CuteQRegularExpressionValidatorCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRegularExpressionValidatorCall6 cuteCall = reinterpret_cast<CuteQRegularExpressionValidatorCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRegularExpressionValidatorCall7 cuteCall = reinterpret_cast<CuteQRegularExpressionValidatorCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRegularExpressionValidatorCall8 cuteCall = reinterpret_cast<CuteQRegularExpressionValidatorCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return QRegularExpressionValidator::metaObject();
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
    return QRegularExpressionValidator::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRegularExpressionValidator::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QRegularExpressionValidator10metaObjectEv(
    const QRegularExpressionValidator *self) {
  return self->metaObject();
}

//  void *QRegularExpressionValidator::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QRegularExpressionValidator11qt_metacastEPKc(
    QRegularExpressionValidator *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRegularExpressionValidator::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QRegularExpressionValidator11qt_metacallEN11QMetaObject4CallEiPPv(
    QRegularExpressionValidator *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRegularExpressionValidator::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QRegularExpressionValidator2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRegularExpressionValidator::tr(s, c, n));
}

//  QRegularExpressionValidator::QRegularExpressionValidator(QObject *parent)
extern "C" Q_DECL_EXPORT
QRegularExpressionValidator *ritual_ZN27QRegularExpressionValidatorC1EP7QObject(
    QObject *parent) {
  return new CuteQRegularExpressionValidator(parent);
}

//  QRegularExpressionValidator::QRegularExpressionValidator(const
//      QRegularExpression &re, QObject *parent)
extern "C" Q_DECL_EXPORT
QRegularExpressionValidator *ritual_ZN27QRegularExpressionValidatorC1ERK18QRegularExpressionP7QObject(
    const QRegularExpression *re,
    QObject *parent) {
  return new CuteQRegularExpressionValidator(*re, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQRegularExpressionValidator final : public CuteQRegularExpressionValidator {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQRegularExpressionValidator(CuteEnd end)
      : CuteQRegularExpressionValidator(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQRegularExpressionValidator() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QRegularExpressionValidator(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQRegularExpressionValidator));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QRegularExpressionValidator *ritual_cute_place_QRegularExpressionValidator(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQRegularExpressionValidator(
      reinterpret_cast<CutePlacedQRegularExpressionValidator::CuteEnd>(end));
}

//  QRegularExpressionValidator::~QRegularExpressionValidator()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QRegularExpressionValidatorD1Ev(
    QRegularExpressionValidator *self) {
  delete self;
}

//  QValidator::State QRegularExpressionValidator::validate(QString &input,
//      int &pos) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_ZNK27QRegularExpressionValidator8validateER7QStringRi(
    const QRegularExpressionValidator *self,
    QString *input,
    int *pos) {
  return self->validate(*input, *pos);
}

//  QRegularExpression QRegularExpressionValidator::regularExpression() const
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_ZNK27QRegularExpressionValidator17regularExpressionEv(
    const QRegularExpressionValidator *self) {
  return new QRegularExpression(self->regularExpression());
}

//  void QRegularExpressionValidator::setRegularExpression(const
//      QRegularExpression &re)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QRegularExpressionValidator20setRegularExpressionERK18QRegularExpression(
    QRegularExpressionValidator *self,
    const QRegularExpression *re) {
  self->setRegularExpression(*re);
}

//  void QRegularExpressionValidator::regularExpressionChanged(const
//      QRegularExpression &re)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QRegularExpressionValidator24regularExpressionChangedERK18QRegularExpression(
    QRegularExpressionValidator *self,
    const QRegularExpression *re) {
  self->regularExpressionChanged(*re);
}

//  a Python function taken by a CuteQRegularExpressionValidator, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRegularExpressionValidator(
    QRegularExpressionValidator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRegularExpressionValidator *>(self)->take(key, call);
}

//  the method list moc wrote for QRegularExpressionValidator, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRegularExpressionValidator() {
  return &QRegularExpressionValidator::staticMetaObject;
}

//  QValidator::State QRegularExpressionValidator::validate(QString &input,
//      int &pos) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_own_ZNK27QRegularExpressionValidator8validateER7QStringRi(
    const QRegularExpressionValidator *self,
    QString *input,
    int *pos) {
  return self->QRegularExpressionValidator::validate(*input, *pos);
}

#endif  // QT_CONFIG(regularexpression)
#endif  // !defined(QT_NO_VALIDATOR)
