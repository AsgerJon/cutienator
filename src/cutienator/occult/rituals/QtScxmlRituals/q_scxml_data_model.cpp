//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmldatamodel.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmldatamodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtScxml/qscxmlevent.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QBindable>
#include <QtScxml/QScxmlStateMachine>

//  A QScxmlDataModel that Python can take functions over in. Every QScxmlDataModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQScxmlDataModelCall0)(const void *, const QMap<QString, QVariant> *, int *);
typedef QString * (*CuteQScxmlDataModelCall1)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef bool (*CuteQScxmlDataModelCall2)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef const QVariant * (*CuteQScxmlDataModelCall3)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef void (*CuteQScxmlDataModelCall4)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef void (*CuteQScxmlDataModelCall5)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef void (*CuteQScxmlDataModelCall6)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef void (*CuteQScxmlDataModelCall7)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, QScxmlDataModel::ForeachLoopBody *, int *);
typedef void (*CuteQScxmlDataModelCall8)(const void *, const QScxmlEvent *, int *);
typedef const QVariant * (*CuteQScxmlDataModelCall9)(const void *, const QString *, int *);
typedef bool (*CuteQScxmlDataModelCall10)(const void *, const QString *, int *);
typedef bool (*CuteQScxmlDataModelCall11)(const void *, const QString *, const QVariant *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlDataModelCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlDataModelCall13)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlDataModelCall14)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlDataModelCall15)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlDataModelCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlDataModelCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlDataModelCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQScxmlDataModel : public QScxmlDataModel {
public:
  using QScxmlDataModel::QScxmlDataModel;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QScxmlDataModel5setupERK4QMapI7QString8QVariantE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel16evaluateToStringEiPb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel14evaluateToBoolEiPb")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel17evaluateToVariantEiPb")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel14evaluateToVoidEiPb")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel18evaluateAssignmentEiPb")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel22evaluateInitializationEiPb")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel15evaluateForeachEiPbPNS_15ForeachLoopBodyE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel13setScxmlEventERK11QScxmlEvent")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlDataModel13scxmlPropertyERK7QString")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlDataModel16hasScxmlPropertyERK7QString")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel16setScxmlPropertyERK7QStringRK8QVariantS2_")) {
      taken[11] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QScxmlDataModel::setup(const QVariantMap &initialDataValues)
  bool setup(const QVariantMap &initialDataValues) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall0 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &initialDataValues, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QString QScxmlDataModel::evaluateToString(QScxmlExecutableContent::Ev
  //      aluatorId id, bool *ok)
  QString evaluateToString(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall1 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall1>(taken[1]);
      QString * cuteGiven = cuteCall(this, id, ok, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  bool
  //      QScxmlDataModel::evaluateToBool(QScxmlExecutableContent::Evaluato
  //      rId id, bool *ok)
  bool evaluateToBool(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall2 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, id, ok, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QVariant QScxmlDataModel::evaluateToVariant(QScxmlExecutableContent::
  //      EvaluatorId id, bool *ok)
  QVariant evaluateToVariant(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall3 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, id, ok, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVariant();
  }

  //  void
  //      QScxmlDataModel::evaluateToVoid(QScxmlExecutableContent::Evaluato
  //      rId id, bool *ok)
  void evaluateToVoid(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall4 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall4>(taken[4]);
      cuteCall(this, id, ok, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QScxmlDataModel::evaluateAssignment(QScxmlExecutableContent::Eva
  //      luatorId id, bool *ok)
  void evaluateAssignment(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall5 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall5>(taken[5]);
      cuteCall(this, id, ok, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QScxmlDataModel::evaluateInitialization(QScxmlExecutableContent:
  //      :EvaluatorId id, bool *ok)
  void evaluateInitialization(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall6 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall6>(taken[6]);
      cuteCall(this, id, ok, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QScxmlDataModel::evaluateForeach(QScxmlExecutableContent::Evaluat
  //      orId id, bool *ok, ForeachLoopBody *body)
  void evaluateForeach(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok,
      QScxmlDataModel::ForeachLoopBody *body) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall7 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall7>(taken[7]);
      cuteCall(this, id, ok, body, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QScxmlDataModel::setScxmlEvent(const QScxmlEvent &event)
  void setScxmlEvent(const QScxmlEvent &event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall8 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall8>(taken[8]);
      cuteCall(this, &event, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QVariant QScxmlDataModel::scxmlProperty(const QString &name) const
  QVariant scxmlProperty(const QString &name) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall9 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall9>(taken[9]);
      const QVariant * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVariant();
  }

  //  bool QScxmlDataModel::hasScxmlProperty(const QString &name) const
  bool hasScxmlProperty(const QString &name) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall10 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QScxmlDataModel::setScxmlProperty(const QString &name, const
  //      QVariant &value, const QString &context)
  bool setScxmlProperty(
      const QString &name,
      const QVariant &value,
      const QString &context) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall11 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &name, &value, &context, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall12 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall13 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall14 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall15 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall16 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall17 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall17>(taken[17]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQScxmlDataModelCall18 cuteCall = reinterpret_cast<CuteQScxmlDataModelCall18>(taken[18]);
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
    return cuteClassMeta ? cuteClassMeta : QScxmlDataModel::metaObject();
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
    return QScxmlDataModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QScxmlDataModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QScxmlDataModel10metaObjectEv(
    const QScxmlDataModel *self) {
  return self->metaObject();
}

//  void *QScxmlDataModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QScxmlDataModel11qt_metacastEPKc(
    QScxmlDataModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScxmlDataModel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QScxmlDataModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QScxmlDataModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScxmlDataModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QScxmlDataModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScxmlDataModel::tr(s, c, n));
}

//  QScxmlDataModelPrivate *QScxmlDataModel::d_func()
extern "C" Q_DECL_EXPORT
QScxmlDataModelPrivate *ritual_ZN15QScxmlDataModel6d_funcEv(
    QScxmlDataModel *self) {
  return self->d_func();
}

//  const QScxmlDataModelPrivate *QScxmlDataModel::d_func() const
extern "C" Q_DECL_EXPORT
const QScxmlDataModelPrivate *ritual_ZNK15QScxmlDataModel6d_funcEv(
    const QScxmlDataModel *self) {
  return self->d_func();
}

//  QScxmlDataModel *QScxmlDataModel::createScxmlDataModel(const QString
//      &pluginKey)
extern "C" Q_DECL_EXPORT
QScxmlDataModel *ritual_ZN15QScxmlDataModel20createScxmlDataModelERK7QString(
    const QString *pluginKey) {
  return QScxmlDataModel::createScxmlDataModel(*pluginKey);
}

//  void QScxmlDataModel::setStateMachine(QScxmlStateMachine *stateMachine)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlDataModel15setStateMachineEP18QScxmlStateMachine(
    QScxmlDataModel *self,
    QScxmlStateMachine *stateMachine) {
  self->setStateMachine(stateMachine);
}

//  QScxmlStateMachine *QScxmlDataModel::stateMachine() const
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_ZNK15QScxmlDataModel12stateMachineEv(
    const QScxmlDataModel *self) {
  return self->stateMachine();
}

//  QBindable<QScxmlStateMachine *> QScxmlDataModel::bindableStateMachine()
extern "C" Q_DECL_EXPORT
QBindable<QScxmlStateMachine *> *ritual_ZN15QScxmlDataModel20bindableStateMachineEv(
    QScxmlDataModel *self) {
  return new QBindable<QScxmlStateMachine *>(self->bindableStateMachine());
}

//  bool QScxmlDataModel::setup(const QVariantMap &initialDataValues)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QScxmlDataModel5setupERK4QMapI7QString8QVariantE(
    QScxmlDataModel *self,
    const QMap<QString, QVariant> *initialDataValues) {
  return self->setup(*initialDataValues);
}

//  QString
//      QScxmlDataModel::evaluateToString(QScxmlExecutableContent::EvaluatorI
//      d id, bool *ok)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QScxmlDataModel16evaluateToStringEiPb(
    QScxmlDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  return new QString(self->evaluateToString(id, ok));
}

//  bool QScxmlDataModel::evaluateToBool(QScxmlExecutableContent::EvaluatorId
//      id, bool *ok)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QScxmlDataModel14evaluateToBoolEiPb(
    QScxmlDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  return self->evaluateToBool(id, ok);
}

//  QVariant
//      QScxmlDataModel::evaluateToVariant(QScxmlExecutableContent::Evaluator
//      Id id, bool *ok)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN15QScxmlDataModel17evaluateToVariantEiPb(
    QScxmlDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  return new QVariant(self->evaluateToVariant(id, ok));
}

//  void QScxmlDataModel::evaluateToVoid(QScxmlExecutableContent::EvaluatorId
//      id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlDataModel14evaluateToVoidEiPb(
    QScxmlDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->evaluateToVoid(id, ok);
}

//  void
//      QScxmlDataModel::evaluateAssignment(QScxmlExecutableContent::Evaluato
//      rId id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlDataModel18evaluateAssignmentEiPb(
    QScxmlDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->evaluateAssignment(id, ok);
}

//  void QScxmlDataModel::evaluateInitialization(QScxmlExecutableContent::Eva
//      luatorId id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlDataModel22evaluateInitializationEiPb(
    QScxmlDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->evaluateInitialization(id, ok);
}

//  void
//      QScxmlDataModel::evaluateForeach(QScxmlExecutableContent::EvaluatorId
//      id, bool *ok, ForeachLoopBody *body)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlDataModel15evaluateForeachEiPbPNS_15ForeachLoopBodyE(
    QScxmlDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok,
    QScxmlDataModel::ForeachLoopBody *body) {
  self->evaluateForeach(id, ok, body);
}

//  void QScxmlDataModel::setScxmlEvent(const QScxmlEvent &event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlDataModel13setScxmlEventERK11QScxmlEvent(
    QScxmlDataModel *self,
    const QScxmlEvent *event) {
  self->setScxmlEvent(*event);
}

//  QVariant QScxmlDataModel::scxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QScxmlDataModel13scxmlPropertyERK7QString(
    const QScxmlDataModel *self,
    const QString *name) {
  return new QVariant(self->scxmlProperty(*name));
}

//  bool QScxmlDataModel::hasScxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QScxmlDataModel16hasScxmlPropertyERK7QString(
    const QScxmlDataModel *self,
    const QString *name) {
  return self->hasScxmlProperty(*name);
}

//  bool QScxmlDataModel::setScxmlProperty(const QString &name, const
//      QVariant &value, const QString &context)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QScxmlDataModel16setScxmlPropertyERK7QStringRK8QVariantS2_(
    QScxmlDataModel *self,
    const QString *name,
    const QVariant *value,
    const QString *context) {
  return self->setScxmlProperty(*name, *value, *context);
}

//  void QScxmlDataModel::stateMachineChanged(QScxmlStateMachine
//      *stateMachine)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QScxmlDataModel19stateMachineChangedEP18QScxmlStateMachine(
    QScxmlDataModel *self,
    QScxmlStateMachine *stateMachine) {
  self->stateMachineChanged(stateMachine);
}

//  a Python function taken by a CuteQScxmlDataModel, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlDataModel(
    QScxmlDataModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlDataModel *>(self)->take(key, call);
}

//  the method list moc wrote for QScxmlDataModel, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScxmlDataModel() {
  return &QScxmlDataModel::staticMetaObject;
}

//  a QBindable<QScxmlStateMachine *> a ritual of QScxmlDataModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScxmlDataModel__QBindable_QScxmlStateMachine(
    QBindable<QScxmlStateMachine *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QScxmlDataModel::QScxmlDataModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QScxmlDataModel *ritual_ZN15QScxmlDataModelC1EP7QObject(QObject *parent) {
  return new CuteQScxmlDataModel(parent);
}

//  QScxmlDataModel::QScxmlDataModel(QScxmlDataModelPrivate &dd, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QScxmlDataModel *ritual_ZN15QScxmlDataModelC1ER22QScxmlDataModelPrivateP7QObject(
    QScxmlDataModelPrivate *dd,
    QObject *parent) {
  return new CuteQScxmlDataModel(*dd, parent);
}
