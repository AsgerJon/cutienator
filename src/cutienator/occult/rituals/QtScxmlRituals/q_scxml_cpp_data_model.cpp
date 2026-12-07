//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlcppdatamodel.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlcppdatamodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtScxml/qscxmlevent.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QScxmlCppDataModel that Python can take functions over in. Every QScxmlCppDataModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQScxmlCppDataModelCall0)(const void *, const QMap<QString, QVariant> *, int *);
typedef void (*CuteQScxmlCppDataModelCall1)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef void (*CuteQScxmlCppDataModelCall2)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef void (*CuteQScxmlCppDataModelCall3)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, QScxmlDataModel::ForeachLoopBody *, int *);
typedef const QVariant * (*CuteQScxmlCppDataModelCall4)(const void *, const QString *, int *);
typedef bool (*CuteQScxmlCppDataModelCall5)(const void *, const QString *, int *);
typedef bool (*CuteQScxmlCppDataModelCall6)(const void *, const QString *, const QVariant *, const QString *, int *);
typedef QString * (*CuteQScxmlCppDataModelCall7)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef bool (*CuteQScxmlCppDataModelCall8)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef const QVariant * (*CuteQScxmlCppDataModelCall9)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
typedef void (*CuteQScxmlCppDataModelCall10)(const void *, QScxmlExecutableContent::EvaluatorId, bool *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlCppDataModelCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlCppDataModelCall12)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlCppDataModelCall13)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlCppDataModelCall14)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlCppDataModelCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlCppDataModelCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlCppDataModelCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQScxmlCppDataModel : public QScxmlCppDataModel {
public:
  using QScxmlCppDataModel::QScxmlCppDataModel;
  void *taken[18] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QScxmlDataModel5setupERK4QMapI7QString8QVariantE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel18evaluateAssignmentEiPb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel22evaluateInitializationEiPb")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel15evaluateForeachEiPbPNS_15ForeachLoopBodyE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlDataModel13scxmlPropertyERK7QString")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QScxmlDataModel16hasScxmlPropertyERK7QString")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel16setScxmlPropertyERK7QStringRK8QVariantS2_")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel16evaluateToStringEiPb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel14evaluateToBoolEiPb")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel17evaluateToVariantEiPb")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QScxmlDataModel14evaluateToVoidEiPb")) {
      taken[10] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QScxmlCppDataModel::setup(const QVariantMap &initialDataValues)
  bool setup(const QVariantMap &initialDataValues) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall0 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &initialDataValues, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QScxmlCppDataModel::setup(initialDataValues);
  }

  //  void QScxmlCppDataModel::evaluateAssignment(QScxmlExecutableContent::
  //      EvaluatorId id, bool *ok)
  void evaluateAssignment(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall1 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall1>(taken[1]);
      cuteCall(this, id, ok, &cuteHandled);
      if (cuteHandled) return;
    }
    QScxmlCppDataModel::evaluateAssignment(id, ok);
  }

  //  void QScxmlCppDataModel::evaluateInitialization(QScxmlExecutableConte
  //      nt::EvaluatorId id, bool *ok)
  void evaluateInitialization(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall2 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall2>(taken[2]);
      cuteCall(this, id, ok, &cuteHandled);
      if (cuteHandled) return;
    }
    QScxmlCppDataModel::evaluateInitialization(id, ok);
  }

  //  void QScxmlCppDataModel::evaluateForeach(QScxmlExecutableContent::Eva
  //      luatorId id, bool *ok, ForeachLoopBody *body)
  void evaluateForeach(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok,
      QScxmlDataModel::ForeachLoopBody *body) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall3 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall3>(taken[3]);
      cuteCall(this, id, ok, body, &cuteHandled);
      if (cuteHandled) return;
    }
    QScxmlCppDataModel::evaluateForeach(id, ok, body);
  }

  //  QVariant QScxmlCppDataModel::scxmlProperty(const QString &name) const
  QVariant scxmlProperty(const QString &name) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall4 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall4>(taken[4]);
      const QVariant * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QScxmlCppDataModel::scxmlProperty(name);
  }

  //  bool QScxmlCppDataModel::hasScxmlProperty(const QString &name) const
  bool hasScxmlProperty(const QString &name) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall5 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QScxmlCppDataModel::hasScxmlProperty(name);
  }

  //  bool QScxmlCppDataModel::setScxmlProperty(const QString &name, const
  //      QVariant &value, const QString &context)
  bool setScxmlProperty(
      const QString &name,
      const QVariant &value,
      const QString &context) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall6 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &name, &value, &context, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QScxmlCppDataModel::setScxmlProperty(name, value, context);
  }

  //  QString QScxmlDataModel::evaluateToString(QScxmlExecutableContent::Ev
  //      aluatorId id, bool *ok)
  QString evaluateToString(
      QScxmlExecutableContent::EvaluatorId id,
      bool *ok) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall7 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall8 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall9 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall10 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall10>(taken[10]);
      cuteCall(this, id, ok, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall11 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall12 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall13 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall14 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall15 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall16 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall16>(taken[16]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQScxmlCppDataModelCall17 cuteCall = reinterpret_cast<CuteQScxmlCppDataModelCall17>(taken[17]);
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
    return cuteClassMeta ? cuteClassMeta : QScxmlCppDataModel::metaObject();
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
    return QScxmlCppDataModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QScxmlCppDataModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QScxmlCppDataModel10metaObjectEv(
    const QScxmlCppDataModel *self) {
  return self->metaObject();
}

//  void *QScxmlCppDataModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QScxmlCppDataModel11qt_metacastEPKc(
    QScxmlCppDataModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScxmlCppDataModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QScxmlCppDataModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QScxmlCppDataModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScxmlCppDataModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QScxmlCppDataModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScxmlCppDataModel::tr(s, c, n));
}

//  QScxmlCppDataModelPrivate *QScxmlCppDataModel::d_func()
extern "C" Q_DECL_EXPORT
QScxmlCppDataModelPrivate *ritual_ZN18QScxmlCppDataModel6d_funcEv(
    QScxmlCppDataModel *self) {
  return self->d_func();
}

//  const QScxmlCppDataModelPrivate *QScxmlCppDataModel::d_func() const
extern "C" Q_DECL_EXPORT
const QScxmlCppDataModelPrivate *ritual_ZNK18QScxmlCppDataModel6d_funcEv(
    const QScxmlCppDataModel *self) {
  return self->d_func();
}

//  bool QScxmlCppDataModel::setup(const QVariantMap &initialDataValues)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QScxmlCppDataModel5setupERK4QMapI7QString8QVariantE(
    QScxmlCppDataModel *self,
    const QMap<QString, QVariant> *initialDataValues) {
  return self->setup(*initialDataValues);
}

//  void QScxmlCppDataModel::evaluateAssignment(QScxmlExecutableContent::Eval
//      uatorId id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlCppDataModel18evaluateAssignmentEiPb(
    QScxmlCppDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->evaluateAssignment(id, ok);
}

//  void QScxmlCppDataModel::evaluateInitialization(QScxmlExecutableContent::
//      EvaluatorId id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlCppDataModel22evaluateInitializationEiPb(
    QScxmlCppDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->evaluateInitialization(id, ok);
}

//  void
//      QScxmlCppDataModel::evaluateForeach(QScxmlExecutableContent::Evaluato
//      rId id, bool *ok, ForeachLoopBody *body)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlCppDataModel15evaluateForeachEiPbPN15QScxmlDataModel15ForeachLoopBodyE(
    QScxmlCppDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok,
    QScxmlDataModel::ForeachLoopBody *body) {
  self->evaluateForeach(id, ok, body);
}

//  void QScxmlCppDataModel::setScxmlEvent(const QScxmlEvent &scxmlEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlCppDataModel13setScxmlEventERK11QScxmlEvent(
    QScxmlCppDataModel *self,
    const QScxmlEvent *scxmlEvent) {
  self->setScxmlEvent(*scxmlEvent);
}

//  const QScxmlEvent &QScxmlCppDataModel::scxmlEvent() const
extern "C" Q_DECL_EXPORT
QScxmlEvent *ritual_ZNK18QScxmlCppDataModel10scxmlEventEv(
    const QScxmlCppDataModel *self) {
  return new QScxmlEvent(self->scxmlEvent());
}

//  QVariant QScxmlCppDataModel::scxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QScxmlCppDataModel13scxmlPropertyERK7QString(
    const QScxmlCppDataModel *self,
    const QString *name) {
  return new QVariant(self->scxmlProperty(*name));
}

//  bool QScxmlCppDataModel::hasScxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QScxmlCppDataModel16hasScxmlPropertyERK7QString(
    const QScxmlCppDataModel *self,
    const QString *name) {
  return self->hasScxmlProperty(*name);
}

//  bool QScxmlCppDataModel::setScxmlProperty(const QString &name, const
//      QVariant &value, const QString &context)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QScxmlCppDataModel16setScxmlPropertyERK7QStringRK8QVariantS2_(
    QScxmlCppDataModel *self,
    const QString *name,
    const QVariant *value,
    const QString *context) {
  return self->setScxmlProperty(*name, *value, *context);
}

//  bool QScxmlCppDataModel::inState(const QString &stateName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QScxmlCppDataModel7inStateERK7QString(
    const QScxmlCppDataModel *self,
    const QString *stateName) {
  return self->inState(*stateName);
}

//  a Python function taken by a CuteQScxmlCppDataModel, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlCppDataModel(
    QScxmlCppDataModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlCppDataModel *>(self)->take(key, call);
}

//  the method list moc wrote for QScxmlCppDataModel, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScxmlCppDataModel() {
  return &QScxmlCppDataModel::staticMetaObject;
}

//  QVariant QScxmlCppDataModel::scxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK18QScxmlCppDataModel13scxmlPropertyERK7QString(
    const QScxmlCppDataModel *self,
    const QString *name) {
  return new QVariant(self->QScxmlCppDataModel::scxmlProperty(*name));
}

//  bool QScxmlCppDataModel::hasScxmlProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QScxmlCppDataModel16hasScxmlPropertyERK7QString(
    const QScxmlCppDataModel *self,
    const QString *name) {
  return self->QScxmlCppDataModel::hasScxmlProperty(*name);
}

//  bool QScxmlCppDataModel::setScxmlProperty(const QString &name, const
//      QVariant &value, const QString &context)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QScxmlCppDataModel16setScxmlPropertyERK7QStringRK8QVariantS2_(
    QScxmlCppDataModel *self,
    const QString *name,
    const QVariant *value,
    const QString *context) {
  return self->QScxmlCppDataModel::setScxmlProperty(*name, *value, *context);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QScxmlCppDataModel::setup(const QVariantMap &initialDataValues)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QScxmlCppDataModel5setupERK4QMapI7QString8QVariantE(
    QScxmlCppDataModel *self,
    const QMap<QString, QVariant> *initialDataValues) {
  return self->QScxmlCppDataModel::setup(*initialDataValues);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QScxmlCppDataModel::QScxmlCppDataModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QScxmlCppDataModel *ritual_ZN18QScxmlCppDataModelC1EP7QObject(
    QObject *parent) {
  return new CuteQScxmlCppDataModel(parent);
}

//  void QScxmlCppDataModel::evaluateAssignment(QScxmlExecutableContent::Eval
//      uatorId id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QScxmlCppDataModel18evaluateAssignmentEiPb(
    QScxmlCppDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->QScxmlCppDataModel::evaluateAssignment(id, ok);
}

//  void QScxmlCppDataModel::evaluateInitialization(QScxmlExecutableContent::
//      EvaluatorId id, bool *ok)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QScxmlCppDataModel22evaluateInitializationEiPb(
    QScxmlCppDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok) {
  self->QScxmlCppDataModel::evaluateInitialization(id, ok);
}

//  void
//      QScxmlCppDataModel::evaluateForeach(QScxmlExecutableContent::Evaluato
//      rId id, bool *ok, ForeachLoopBody *body)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QScxmlCppDataModel15evaluateForeachEiPbPN15QScxmlDataModel15ForeachLoopBodyE(
    QScxmlCppDataModel *self,
    QScxmlExecutableContent::EvaluatorId id,
    bool *ok,
    QScxmlDataModel::ForeachLoopBody *body) {
  self->QScxmlCppDataModel::evaluateForeach(id, ok, body);
}
