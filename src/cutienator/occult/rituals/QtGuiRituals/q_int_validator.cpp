//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qvalidator.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQIntValidator', 'CutePlacedQIntValidator',
//  'ritual_cute_placed_size_QIntValidator',
//  'ritual_cute_place_QIntValidator', written by hand on 2026-12-24, and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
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
      int cuteHandled = 0;
      CuteQIntValidatorCall0 cuteCall = reinterpret_cast<CuteQIntValidatorCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &a0, &a1, &cuteHandled);
      if (cuteHandled) return static_cast<QValidator::State>(cuteGiven);
    }
    return QIntValidator::validate(a0, a1);
  }
#endif  // !defined(QT_NO_VALIDATOR)

#if !defined(QT_NO_VALIDATOR)
  //  void QIntValidator::fixup(QString &input) const
  void fixup(QString &input) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQIntValidatorCall1 cuteCall = reinterpret_cast<CuteQIntValidatorCall1>(taken[1]);
      cuteCall(this, &input, &cuteHandled);
      if (cuteHandled) return;
    }
    QIntValidator::fixup(input);
  }
#endif  // !defined(QT_NO_VALIDATOR)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQIntValidatorCall2 cuteCall = reinterpret_cast<CuteQIntValidatorCall2>(taken[2]);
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
      CuteQIntValidatorCall3 cuteCall = reinterpret_cast<CuteQIntValidatorCall3>(taken[3]);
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
      CuteQIntValidatorCall4 cuteCall = reinterpret_cast<CuteQIntValidatorCall4>(taken[4]);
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
      CuteQIntValidatorCall5 cuteCall = reinterpret_cast<CuteQIntValidatorCall5>(taken[5]);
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
      CuteQIntValidatorCall6 cuteCall = reinterpret_cast<CuteQIntValidatorCall6>(taken[6]);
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
      CuteQIntValidatorCall7 cuteCall = reinterpret_cast<CuteQIntValidatorCall7>(taken[7]);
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
      CuteQIntValidatorCall8 cuteCall = reinterpret_cast<CuteQIntValidatorCall8>(taken[8]);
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
    return QIntValidator::metaObject();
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

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQIntValidator final : public CuteQIntValidator {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQIntValidator(CuteEnd end)
      : CuteQIntValidator(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQIntValidator() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QIntValidator(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQIntValidator));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QIntValidator *ritual_cute_place_QIntValidator(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQIntValidator(
      reinterpret_cast<CutePlacedQIntValidator::CuteEnd>(end));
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
