//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlnulldatamodel.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlnulldatamodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtScxml/qscxmlevent.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QScxmlNullDataModel that Python can take functions over in. Every QScxmlNullDataModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQScxmlNullDataModelCall0)(const void *, const QMap<QString, QVariant> *, int *);
typedef void (*CuteQScxmlNullDataModelCall1)(const void *, const QScxmlEvent *, int *);
typedef const QVariant * (*CuteQScxmlNullDataModelCall2)(const void *, const QString *, int *);
typedef bool (*CuteQScxmlNullDataModelCall3)(const void *, const QString *, int *);
typedef bool (*CuteQScxmlNullDataModelCall4)(const void *, const QString *, const QVariant *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlNullDataModelCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlNullDataModelCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlNullDataModelCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlNullDataModelCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlNullDataModelCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlNullDataModelCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlNullDataModelCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQScxmlNullDataModel : public QScxmlNullDataModel {
public:
  using QScxmlNullDataModel::QScxmlNullDataModel;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QScxmlDataModel5setupERK4QMapI7QString8QVariantE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel13setScxmlEventERK11QScxmlEvent")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlDataModel13scxmlPropertyERK7QString")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlDataModel16hasScxmlPropertyERK7QString")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel16setScxmlPropertyERK7QStringRK8QVariantS2_")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QScxmlNullDataModel::setup(const QVariantMap &initialDataValues)
  bool setup(const QVariantMap &initialDataValues) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall0 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &initialDataValues, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QScxmlNullDataModel::setup(initialDataValues);
  }

  //  void QScxmlNullDataModel::setScxmlEvent(const QScxmlEvent &event)
  void setScxmlEvent(const QScxmlEvent &event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall1 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall1>(taken[1]);
      cuteCall(this, &event, &cuteHandled);
      if (cuteHandled) return;
    }
    QScxmlNullDataModel::setScxmlEvent(event);
  }

  //  QVariant QScxmlNullDataModel::scxmlProperty(const QString &name)
  //      const
  QVariant scxmlProperty(const QString &name) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall2 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QScxmlNullDataModel::scxmlProperty(name);
  }

  //  bool QScxmlNullDataModel::hasScxmlProperty(const QString &name) const
  bool hasScxmlProperty(const QString &name) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall3 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QScxmlNullDataModel::hasScxmlProperty(name);
  }

  //  bool QScxmlNullDataModel::setScxmlProperty(const QString &name, const
  //      QVariant &value, const QString &context)
  bool setScxmlProperty(
      const QString &name,
      const QVariant &value,
      const QString &context) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall4 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &name, &value, &context, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QScxmlNullDataModel::setScxmlProperty(name, value, context);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall5 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall6 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall7 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall8 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall9 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall10 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall10>(taken[10]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQScxmlNullDataModelCall11 cuteCall = reinterpret_cast<CuteQScxmlNullDataModelCall11>(taken[11]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QScxmlNullDataModel::metaObject();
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
    return QScxmlNullDataModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QScxmlNullDataModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QScxmlNullDataModel10metaObjectEv(
    const QScxmlNullDataModel *self) {
  return self->metaObject();
}

//  void *QScxmlNullDataModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QScxmlNullDataModel11qt_metacastEPKc(
    QScxmlNullDataModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScxmlNullDataModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QScxmlNullDataModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QScxmlNullDataModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScxmlNullDataModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QScxmlNullDataModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScxmlNullDataModel::tr(s, c, n));
}

//  QScxmlNullDataModelPrivate *QScxmlNullDataModel::d_func()
extern "C" Q_DECL_EXPORT
QScxmlNullDataModelPrivate *ritual_ZN19QScxmlNullDataModel6d_funcEv(
    QScxmlNullDataModel *self) {
  return self->d_func();
}

//  const QScxmlNullDataModelPrivate *QScxmlNullDataModel::d_func() const
extern "C" Q_DECL_EXPORT
const QScxmlNullDataModelPrivate *ritual_ZNK19QScxmlNullDataModel6d_funcEv(
    const QScxmlNullDataModel *self) {
  return self->d_func();
}

//  QScxmlNullDataModel::QScxmlNullDataModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QScxmlNullDataModel *ritual_ZN19QScxmlNullDataModelC1EP7QObject(
    QObject *parent) {
  return new CuteQScxmlNullDataModel(parent);
}

//  QScxmlNullDataModel::~QScxmlNullDataModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScxmlNullDataModelD1Ev(QScxmlNullDataModel *self) {
  delete self;
}

//  bool QScxmlNullDataModel::setup(const QVariantMap &initialDataValues)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QScxmlNullDataModel5setupERK4QMapI7QString8QVariantE(
    QScxmlNullDataModel *self,
    const QMap<QString, QVariant> *initialDataValues) {
  return self->setup(*initialDataValues);
}

//  QString QScxmlNullDataModel::evaluateToString(QScxmlExecutableContent::Ev
//      aluatorId id, bool *ok)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QScxmlNullDataModel16evaluateToStringEiPb(
    QScxmlNullDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  return new QString(self->evaluateToString(id, ok));
}

//  bool
//      QScxmlNullDataModel::evaluateToBool(QScxmlExecutableContent::Evaluato
//      rId id, bool *ok)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QScxmlNullDataModel14evaluateToBoolEiPb(
    QScxmlNullDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  return self->evaluateToBool(id, ok);
}

//  QVariant QScxmlNullDataModel::evaluateToVariant(QScxmlExecutableContent::
//      EvaluatorId id, bool *ok)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN19QScxmlNullDataModel17evaluateToVariantEiPb(
    QScxmlNullDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  return new QVariant(self->evaluateToVariant(id, ok));
}

//  void
//      QScxmlNullDataModel::evaluateToVoid(QScxmlExecutableContent::Evaluato
//      rId id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScxmlNullDataModel14evaluateToVoidEiPb(
    QScxmlNullDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->evaluateToVoid(id, ok);
}

//  void QScxmlNullDataModel::evaluateAssignment(QScxmlExecutableContent::Eva
//      luatorId id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScxmlNullDataModel18evaluateAssignmentEiPb(
    QScxmlNullDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->evaluateAssignment(id, ok);
}

//  void QScxmlNullDataModel::evaluateInitialization(QScxmlExecutableContent:
//      :EvaluatorId id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScxmlNullDataModel22evaluateInitializationEiPb(
    QScxmlNullDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->evaluateInitialization(id, ok);
}

//  void
//      QScxmlNullDataModel::evaluateForeach(QScxmlExecutableContent::Evaluat
//      orId id, bool *ok, ForeachLoopBody *body)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScxmlNullDataModel15evaluateForeachEiPbPN15QScxmlDataModel15ForeachLoopBodyE(
    QScxmlNullDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok,
    QScxmlDataModel::ForeachLoopBody *body) {
  self->evaluateForeach(id, ok, body);
}

//  void QScxmlNullDataModel::setScxmlEvent(const QScxmlEvent &event)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QScxmlNullDataModel13setScxmlEventERK11QScxmlEvent(
    QScxmlNullDataModel *self,
    const QScxmlEvent *event) {
  self->setScxmlEvent(*event);
}

//  QVariant QScxmlNullDataModel::scxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK19QScxmlNullDataModel13scxmlPropertyERK7QString(
    const QScxmlNullDataModel *self,
    const QString *name) {
  return new QVariant(self->scxmlProperty(*name));
}

//  bool QScxmlNullDataModel::hasScxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QScxmlNullDataModel16hasScxmlPropertyERK7QString(
    const QScxmlNullDataModel *self,
    const QString *name) {
  return self->hasScxmlProperty(*name);
}

//  bool QScxmlNullDataModel::setScxmlProperty(const QString &name, const
//      QVariant &value, const QString &context)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QScxmlNullDataModel16setScxmlPropertyERK7QStringRK8QVariantS2_(
    QScxmlNullDataModel *self,
    const QString *name,
    const QVariant *value,
    const QString *context) {
  return self->setScxmlProperty(*name, *value, *context);
}

//  a Python function taken by a CuteQScxmlNullDataModel, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlNullDataModel(
    QScxmlNullDataModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlNullDataModel *>(self)->take(key, call);
}

//  the method list moc wrote for QScxmlNullDataModel, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScxmlNullDataModel() {
  return &QScxmlNullDataModel::staticMetaObject;
}

//  void QScxmlNullDataModel::setScxmlEvent(const QScxmlEvent &event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QScxmlNullDataModel13setScxmlEventERK11QScxmlEvent(
    QScxmlNullDataModel *self,
    const QScxmlEvent *event) {
  self->QScxmlNullDataModel::setScxmlEvent(*event);
}

//  QVariant QScxmlNullDataModel::scxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK19QScxmlNullDataModel13scxmlPropertyERK7QString(
    const QScxmlNullDataModel *self,
    const QString *name) {
  return new QVariant(self->QScxmlNullDataModel::scxmlProperty(*name));
}

//  bool QScxmlNullDataModel::hasScxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK19QScxmlNullDataModel16hasScxmlPropertyERK7QString(
    const QScxmlNullDataModel *self,
    const QString *name) {
  return self->QScxmlNullDataModel::hasScxmlProperty(*name);
}

//  bool QScxmlNullDataModel::setScxmlProperty(const QString &name, const
//      QVariant &value, const QString &context)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QScxmlNullDataModel16setScxmlPropertyERK7QStringRK8QVariantS2_(
    QScxmlNullDataModel *self,
    const QString *name,
    const QVariant *value,
    const QString *context) {
  return self->QScxmlNullDataModel::setScxmlProperty(
      *name,
      *value,
      *context);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QScxmlNullDataModel::setup(const QVariantMap &initialDataValues)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QScxmlNullDataModel5setupERK4QMapI7QString8QVariantE(
    QScxmlNullDataModel *self,
    const QMap<QString, QVariant> *initialDataValues) {
  return self->QScxmlNullDataModel::setup(*initialDataValues);
}
