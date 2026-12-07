//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/randominstancing_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/private/randominstancing_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qvectornd.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuick3DRandomInstancing that Python can take functions over in. Every QQuick3DRandomInstancing
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QByteArray * (*CuteQQuick3DRandomInstancingCall0)(const void *, int *, int *);
typedef void * (*CuteQQuick3DRandomInstancingCall1)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DRandomInstancingCall2)(const void *, int *);
typedef void (*CuteQQuick3DRandomInstancingCall3)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DRandomInstancingCall4)(const void *, int *);
typedef void (*CuteQQuick3DRandomInstancingCall5)(const void *, int *);
typedef void (*CuteQQuick3DRandomInstancingCall6)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DRandomInstancingCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DRandomInstancingCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRandomInstancingCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRandomInstancingCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRandomInstancingCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRandomInstancingCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DRandomInstancingCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DRandomInstancing : public QQuick3DRandomInstancing {
public:
  using QQuick3DRandomInstancing::QQuick3DRandomInstancing;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18QQuick3DInstancing17getInstanceBufferEPi")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QByteArray QQuick3DRandomInstancing::getInstanceBuffer(int
  //      *instanceCount)
  QByteArray getInstanceBuffer(int *instanceCount) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall0 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall0>(taken[0]);
      const QByteArray * cuteGiven = cuteCall(this, instanceCount, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuick3DRandomInstancing::getInstanceBuffer(instanceCount);
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DInstancing::updateSpatialNode(QSSGRenderGraphObject
  //      *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall1 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, node, &cuteHandled);
      if (cuteHandled) return static_cast<QSSGRenderGraphObject *>(cuteGiven);
    }
    return QQuick3DInstancing::updateSpatialNode(node);
  }

  //  void QQuick3DObject::markAllDirty()
  void markAllDirty() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall2 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::markAllDirty();
  }

  //  void QQuick3DObject::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall3 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall3>(taken[3]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall4 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall5 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall6 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall7 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall8 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall9 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall10 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall11 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall12 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall12>(taken[12]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuick3DRandomInstancingCall13 cuteCall = reinterpret_cast<CuteQQuick3DRandomInstancingCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DRandomInstancing::metaObject();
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
    return QQuick3DRandomInstancing::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DRandomInstancing::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QQuick3DRandomInstancing10metaObjectEv(
    const QQuick3DRandomInstancing *self) {
  return self->metaObject();
}

//  void *QQuick3DRandomInstancing::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QQuick3DRandomInstancing11qt_metacastEPKc(
    QQuick3DRandomInstancing *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DRandomInstancing::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QQuick3DRandomInstancing11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DRandomInstancing *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DRandomInstancing::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QQuick3DRandomInstancing2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DRandomInstancing::tr(s, c, n));
}

//  QQuick3DRandomInstancing::QQuick3DRandomInstancing(QQuick3DObject
//      *parent)
extern "C" Q_DECL_EXPORT
QQuick3DRandomInstancing *ritual_ZN24QQuick3DRandomInstancingC1EP14QQuick3DObject(
    QQuick3DObject *parent) {
  return new CuteQQuick3DRandomInstancing(parent);
}

//  QQuick3DRandomInstancing::~QQuick3DRandomInstancing()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancingD1Ev(
    QQuick3DRandomInstancing *self) {
  delete self;
}

//  QByteArray QQuick3DRandomInstancing::getInstanceBuffer(int
//      *instanceCount)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN24QQuick3DRandomInstancing17getInstanceBufferEPi(
    QQuick3DRandomInstancing *self,
    int *instanceCount) {
  return new QByteArray(self->getInstanceBuffer(instanceCount));
}

//  int QQuick3DRandomInstancing::instanceCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QQuick3DRandomInstancing13instanceCountEv(
    const QQuick3DRandomInstancing *self) {
  return self->instanceCount();
}

//  int QQuick3DRandomInstancing::randomSeed() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QQuick3DRandomInstancing10randomSeedEv(
    const QQuick3DRandomInstancing *self) {
  return self->randomSeed();
}

//  QQuick3DInstanceRange *QQuick3DRandomInstancing::position() const
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_ZNK24QQuick3DRandomInstancing8positionEv(
    const QQuick3DRandomInstancing *self) {
  return self->position();
}

//  QQuick3DInstanceRange *QQuick3DRandomInstancing::scale() const
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_ZNK24QQuick3DRandomInstancing5scaleEv(
    const QQuick3DRandomInstancing *self) {
  return self->scale();
}

//  QQuick3DInstanceRange *QQuick3DRandomInstancing::rotation() const
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_ZNK24QQuick3DRandomInstancing8rotationEv(
    const QQuick3DRandomInstancing *self) {
  return self->rotation();
}

//  QQuick3DInstanceRange *QQuick3DRandomInstancing::color() const
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_ZNK24QQuick3DRandomInstancing5colorEv(
    const QQuick3DRandomInstancing *self) {
  return self->color();
}

//  QQuick3DInstanceRange *QQuick3DRandomInstancing::customData() const
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_ZNK24QQuick3DRandomInstancing10customDataEv(
    const QQuick3DRandomInstancing *self) {
  return self->customData();
}

//  ColorModel QQuick3DRandomInstancing::colorModel() const
extern "C" Q_DECL_EXPORT
QQuick3DRandomInstancing::ColorModel ritual_ZNK24QQuick3DRandomInstancing10colorModelEv(
    const QQuick3DRandomInstancing *self) {
  return self->colorModel();
}

//  QVector3D QQuick3DRandomInstancing::gridSpacing() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK24QQuick3DRandomInstancing11gridSpacingEv(
    const QQuick3DRandomInstancing *self) {
  return new QVector3D(self->gridSpacing());
}

//  void QQuick3DRandomInstancing::setGridSpacing(const QVector3D
//      &newGridSpacing)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing14setGridSpacingERK9QVector3D(
    QQuick3DRandomInstancing *self,
    const QVector3D *newGridSpacing) {
  self->setGridSpacing(*newGridSpacing);
}

//  void QQuick3DRandomInstancing::setInstanceCount(int instanceCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing16setInstanceCountEi(
    QQuick3DRandomInstancing *self,
    int instanceCount) {
  self->setInstanceCount(instanceCount);
}

//  void QQuick3DRandomInstancing::setRandomSeed(int randomSeed)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing13setRandomSeedEi(
    QQuick3DRandomInstancing *self,
    int randomSeed) {
  self->setRandomSeed(randomSeed);
}

//  void QQuick3DRandomInstancing::setPosition(QQuick3DInstanceRange
//      *position)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing11setPositionEP21QQuick3DInstanceRange(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *position) {
  self->setPosition(position);
}

//  void QQuick3DRandomInstancing::setScale(QQuick3DInstanceRange *scale)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing8setScaleEP21QQuick3DInstanceRange(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *scale) {
  self->setScale(scale);
}

//  void QQuick3DRandomInstancing::setRotation(QQuick3DInstanceRange
//      *rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing11setRotationEP21QQuick3DInstanceRange(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *rotation) {
  self->setRotation(rotation);
}

//  void QQuick3DRandomInstancing::setColor(QQuick3DInstanceRange *color)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing8setColorEP21QQuick3DInstanceRange(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *color) {
  self->setColor(color);
}

//  void QQuick3DRandomInstancing::setCustomData(QQuick3DInstanceRange
//      *customData)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing13setCustomDataEP21QQuick3DInstanceRange(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *customData) {
  self->setCustomData(customData);
}

//  void QQuick3DRandomInstancing::setColorModel(ColorModel colorModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing13setColorModelENS_10ColorModelE(
    QQuick3DRandomInstancing *self,
    QQuick3DRandomInstancing::ColorModel colorModel) {
  self->setColorModel(colorModel);
}

//  void QQuick3DRandomInstancing::instanceCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing20instanceCountChangedEv(
    QQuick3DRandomInstancing *self) {
  self->instanceCountChanged();
}

//  void QQuick3DRandomInstancing::randomSeedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing17randomSeedChangedEv(
    QQuick3DRandomInstancing *self) {
  self->randomSeedChanged();
}

//  void QQuick3DRandomInstancing::positionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing15positionChangedEv(
    QQuick3DRandomInstancing *self) {
  self->positionChanged();
}

//  void QQuick3DRandomInstancing::scaleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing12scaleChangedEv(
    QQuick3DRandomInstancing *self) {
  self->scaleChanged();
}

//  void QQuick3DRandomInstancing::rotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing15rotationChangedEv(
    QQuick3DRandomInstancing *self) {
  self->rotationChanged();
}

//  void QQuick3DRandomInstancing::colorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing12colorChangedEv(
    QQuick3DRandomInstancing *self) {
  self->colorChanged();
}

//  void QQuick3DRandomInstancing::customDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing17customDataChangedEv(
    QQuick3DRandomInstancing *self) {
  self->customDataChanged();
}

//  void QQuick3DRandomInstancing::colorModelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing17colorModelChangedEv(
    QQuick3DRandomInstancing *self) {
  self->colorModelChanged();
}

//  void QQuick3DRandomInstancing::gridSpacingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing18gridSpacingChangedEv(
    QQuick3DRandomInstancing *self) {
  self->gridSpacingChanged();
}

//  void QQuick3DRandomInstancing::handleChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing12handleChangeEv(
    QQuick3DRandomInstancing *self) {
  self->handleChange();
}

//  void QQuick3DRandomInstancing::generateInstanceTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuick3DRandomInstancing21generateInstanceTableEv(
    QQuick3DRandomInstancing *self) {
  self->generateInstanceTable();
}

//  a Python function taken by a CuteQQuick3DRandomInstancing, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DRandomInstancing(
    QQuick3DRandomInstancing *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DRandomInstancing *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DRandomInstancing, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DRandomInstancing() {
  return &QQuick3DRandomInstancing::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuick3DRandomInstancing::m_randomCount
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuick3DRandomInstancing13m_randomCount(
    QQuick3DRandomInstancing *self) {
  return self->m_randomCount;
}

//  writes the data member int QQuick3DRandomInstancing::m_randomCount
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing13m_randomCount(
    QQuick3DRandomInstancing *self,
    int value) {
  self->m_randomCount = value;
}

//  reads the data member int QQuick3DRandomInstancing::m_randomSeed
extern "C" Q_DECL_EXPORT
int ritual_get_24QQuick3DRandomInstancing12m_randomSeed(
    QQuick3DRandomInstancing *self) {
  return self->m_randomSeed;
}

//  writes the data member int QQuick3DRandomInstancing::m_randomSeed
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing12m_randomSeed(
    QQuick3DRandomInstancing *self,
    int value) {
  self->m_randomSeed = value;
}

//  reads the data member bool QQuick3DRandomInstancing::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuick3DRandomInstancing7m_dirty(
    QQuick3DRandomInstancing *self) {
  return self->m_dirty;
}

//  writes the data member bool QQuick3DRandomInstancing::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing7m_dirty(
    QQuick3DRandomInstancing *self,
    bool value) {
  self->m_dirty = value;
}

//  reads the data member bool QQuick3DRandomInstancing::m_gridMode
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuick3DRandomInstancing10m_gridMode(
    QQuick3DRandomInstancing *self) {
  return self->m_gridMode;
}

//  writes the data member bool QQuick3DRandomInstancing::m_gridMode
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing10m_gridMode(
    QQuick3DRandomInstancing *self,
    bool value) {
  self->m_gridMode = value;
}

//  reads the data member QByteArray QQuick3DRandomInstancing::m_instanceData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QQuick3DRandomInstancing14m_instanceData(
    QQuick3DRandomInstancing *self) {
  return &self->m_instanceData;
}

//  writes the data member QByteArray
//      QQuick3DRandomInstancing::m_instanceData
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing14m_instanceData(
    QQuick3DRandomInstancing *self,
    const QByteArray *value) {
  self->m_instanceData = *value;
}

//  reads the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_position
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_get_24QQuick3DRandomInstancing10m_position(
    QQuick3DRandomInstancing *self) {
  return self->m_position;
}

//  writes the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing10m_position(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *value) {
  self->m_position = value;
}

//  reads the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_scale
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_get_24QQuick3DRandomInstancing7m_scale(
    QQuick3DRandomInstancing *self) {
  return self->m_scale;
}

//  writes the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_scale
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing7m_scale(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *value) {
  self->m_scale = value;
}

//  reads the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_rotation
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_get_24QQuick3DRandomInstancing10m_rotation(
    QQuick3DRandomInstancing *self) {
  return self->m_rotation;
}

//  writes the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing10m_rotation(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *value) {
  self->m_rotation = value;
}

//  reads the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_color
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_get_24QQuick3DRandomInstancing7m_color(
    QQuick3DRandomInstancing *self) {
  return self->m_color;
}

//  writes the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing7m_color(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *value) {
  self->m_color = value;
}

//  reads the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_customData
extern "C" Q_DECL_EXPORT
QQuick3DInstanceRange *ritual_get_24QQuick3DRandomInstancing12m_customData(
    QQuick3DRandomInstancing *self) {
  return self->m_customData;
}

//  writes the data member QQuick3DInstanceRange *
//      QQuick3DRandomInstancing::m_customData
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing12m_customData(
    QQuick3DRandomInstancing *self,
    QQuick3DInstanceRange *value) {
  self->m_customData = value;
}

//  reads the data member ColorModel QQuick3DRandomInstancing::m_colorModel
extern "C" Q_DECL_EXPORT
QQuick3DRandomInstancing::ColorModel ritual_get_24QQuick3DRandomInstancing12m_colorModel(
    QQuick3DRandomInstancing *self) {
  return self->m_colorModel;
}

//  writes the data member ColorModel QQuick3DRandomInstancing::m_colorModel
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing12m_colorModel(
    QQuick3DRandomInstancing *self,
    QQuick3DRandomInstancing::ColorModel value) {
  self->m_colorModel = value;
}

//  reads the data member QVector3D QQuick3DRandomInstancing::m_gridSpacing
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_24QQuick3DRandomInstancing13m_gridSpacing(
    QQuick3DRandomInstancing *self) {
  return &self->m_gridSpacing;
}

//  writes the data member QVector3D QQuick3DRandomInstancing::m_gridSpacing
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuick3DRandomInstancing13m_gridSpacing(
    QQuick3DRandomInstancing *self,
    const QVector3D *value) {
  self->m_gridSpacing = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QByteArray QQuick3DRandomInstancing::getInstanceBuffer(int
//      *instanceCount)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_own_ZN24QQuick3DRandomInstancing17getInstanceBufferEPi(
    QQuick3DRandomInstancing *self,
    int *instanceCount) {
  return new QByteArray(
      self->QQuick3DRandomInstancing::getInstanceBuffer(
          instanceCount));
}
