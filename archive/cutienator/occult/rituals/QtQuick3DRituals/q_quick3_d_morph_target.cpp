//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dmorphtarget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dmorphtarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuick3DMorphTarget that Python can take functions over in. Every QQuick3DMorphTarget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuick3DMorphTargetCall0)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DMorphTargetCall1)(const void *, int *);
typedef void (*CuteQQuick3DMorphTargetCall2)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DMorphTargetCall3)(const void *, int *);
typedef void (*CuteQQuick3DMorphTargetCall4)(const void *, int *);
typedef void (*CuteQQuick3DMorphTargetCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DMorphTargetCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DMorphTargetCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DMorphTargetCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DMorphTargetCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DMorphTargetCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DMorphTargetCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DMorphTargetCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DMorphTarget : public QQuick3DMorphTarget {
public:
  using QQuick3DMorphTarget::QQuick3DMorphTarget;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DMorphTarget::updateSpatialNode(QSSGRenderGraphObject
  //      *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall0 call = reinterpret_cast<CuteQQuick3DMorphTargetCall0>(taken[0]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DMorphTarget::updateSpatialNode(node);
  }

  //  void QQuick3DMorphTarget::markAllDirty()
  void markAllDirty() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall1 call = reinterpret_cast<CuteQQuick3DMorphTargetCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DMorphTarget::markAllDirty();
  }

  //  void QQuick3DObject::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall2 call = reinterpret_cast<CuteQQuick3DMorphTargetCall2>(taken[2]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall3 call = reinterpret_cast<CuteQQuick3DMorphTargetCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall4 call = reinterpret_cast<CuteQQuick3DMorphTargetCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall5 call = reinterpret_cast<CuteQQuick3DMorphTargetCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall6 call = reinterpret_cast<CuteQQuick3DMorphTargetCall6>(taken[6]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall7 call = reinterpret_cast<CuteQQuick3DMorphTargetCall7>(taken[7]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall8 call = reinterpret_cast<CuteQQuick3DMorphTargetCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall9 call = reinterpret_cast<CuteQQuick3DMorphTargetCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall10 call = reinterpret_cast<CuteQQuick3DMorphTargetCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall11 call = reinterpret_cast<CuteQQuick3DMorphTargetCall11>(taken[11]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuick3DMorphTargetCall12 call = reinterpret_cast<CuteQQuick3DMorphTargetCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DMorphTarget::metaObject();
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
    return QQuick3DMorphTarget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DMorphTarget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QQuick3DMorphTarget10metaObjectEv(
    const QQuick3DMorphTarget *self) {
  return self->metaObject();
}

//  void *QQuick3DMorphTarget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QQuick3DMorphTarget11qt_metacastEPKc(
    QQuick3DMorphTarget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DMorphTarget::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQuick3DMorphTarget11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DMorphTarget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DMorphTarget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QQuick3DMorphTarget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DMorphTarget::tr(s, c, n));
}

//  QQuick3DMorphTarget::QQuick3DMorphTarget(QQuick3DObject *parent)
extern "C" Q_DECL_EXPORT
QQuick3DMorphTarget *ritual_ZN19QQuick3DMorphTargetC1EP14QQuick3DObject(
    QQuick3DObject *parent) {
  return new CuteQQuick3DMorphTarget(parent);
}

//  QQuick3DMorphTarget::~QQuick3DMorphTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DMorphTargetD1Ev(QQuick3DMorphTarget *self) {
  delete self;
}

//  float QQuick3DMorphTarget::weight() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK19QQuick3DMorphTarget6weightEv(
    const QQuick3DMorphTarget *self) {
  return self->weight();
}

//  MorphTargetAttributes QQuick3DMorphTarget::attributes() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QQuick3DMorphTarget10attributesEv(
    const QQuick3DMorphTarget *self) {
  return static_cast<int>(self->attributes().toInt());
}

//  void QQuick3DMorphTarget::setWeight(float castsShadows)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DMorphTarget9setWeightEf(
    QQuick3DMorphTarget *self,
    float castsShadows) {
  self->setWeight(castsShadows);
}

//  void QQuick3DMorphTarget::setAttributes(QQuick3DMorphTarget::MorphTargetA
//      ttributes attributes)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DMorphTarget13setAttributesE6QFlagsINS_20MorphTargetAttributeEE(
    QQuick3DMorphTarget *self,
    int attributes) {
  self->setAttributes(
      QFlags<QQuick3DMorphTarget::MorphTargetAttribute>::fromInt(attributes));
}

//  void QQuick3DMorphTarget::weightChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DMorphTarget13weightChangedEv(
    QQuick3DMorphTarget *self) {
  self->weightChanged();
}

//  void QQuick3DMorphTarget::attributesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DMorphTarget17attributesChangedEv(
    QQuick3DMorphTarget *self) {
  self->attributesChanged();
}

//  QSSGRenderGraphObject
//      *QQuick3DMorphTarget::updateSpatialNode(QSSGRenderGraphObject *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_ZN19QQuick3DMorphTarget17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DMorphTarget *self,
    QSSGRenderGraphObject *node) {
  return self->updateSpatialNode(node);
}

//  void QQuick3DMorphTarget::markAllDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DMorphTarget12markAllDirtyEv(
    QQuick3DMorphTarget *self) {
  self->markAllDirty();
}

//  size_t QQuick3DMorphTarget::numAttribs()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN19QQuick3DMorphTarget10numAttribsEv(
    QQuick3DMorphTarget *self) {
  return self->numAttribs();
}

//  void QQuick3DMorphTarget::markDirty(QSSGMorphTargetDirtyType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DMorphTarget9markDirtyENS_24QSSGMorphTargetDirtyTypeE(
    QQuick3DMorphTarget *self,
    QQuick3DMorphTarget::QSSGMorphTargetDirtyType type) {
  self->markDirty(type);
}

//  a Python function taken by a CuteQQuick3DMorphTarget, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DMorphTarget(
    QQuick3DMorphTarget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DMorphTarget *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DMorphTarget, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DMorphTarget() {
  return &QQuick3DMorphTarget::staticMetaObject;
}

//  QSSGRenderGraphObject
//      *QQuick3DMorphTarget::updateSpatialNode(QSSGRenderGraphObject *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_own_ZN19QQuick3DMorphTarget17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DMorphTarget *self,
    QSSGRenderGraphObject *node) {
  return self->QQuick3DMorphTarget::updateSpatialNode(node);
}

//  void QQuick3DMorphTarget::markAllDirty()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuick3DMorphTarget12markAllDirtyEv(
    QQuick3DMorphTarget *self) {
  self->QQuick3DMorphTarget::markAllDirty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member quint32 QQuick3DMorphTarget::m_dirtyAttributes
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QQuick3DMorphTarget17m_dirtyAttributes(
    QQuick3DMorphTarget *self) {
  return self->m_dirtyAttributes;
}

//  writes the data member quint32 QQuick3DMorphTarget::m_dirtyAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DMorphTarget17m_dirtyAttributes(
    QQuick3DMorphTarget *self,
    quint32 value) {
  self->m_dirtyAttributes = value;
}

//  reads the data member float QQuick3DMorphTarget::m_weight
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuick3DMorphTarget8m_weight(QQuick3DMorphTarget *self) {
  return self->m_weight;
}

//  writes the data member float QQuick3DMorphTarget::m_weight
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DMorphTarget8m_weight(
    QQuick3DMorphTarget *self,
    float value) {
  self->m_weight = value;
}

//  reads the data member MorphTargetAttributes
//      QQuick3DMorphTarget::m_attributes
extern "C" Q_DECL_EXPORT
int ritual_get_19QQuick3DMorphTarget12m_attributes(
    QQuick3DMorphTarget *self) {
  return static_cast<int>(self->m_attributes.toInt());
}

//  writes the data member MorphTargetAttributes
//      QQuick3DMorphTarget::m_attributes
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DMorphTarget12m_attributes(
    QQuick3DMorphTarget *self,
    int value) {
  self->m_attributes = QFlags<QQuick3DMorphTarget::MorphTargetAttribute>::fromInt(value);
}

//  reads the data member size_t QQuick3DMorphTarget::m_numAttribs
extern "C" Q_DECL_EXPORT
size_t ritual_get_19QQuick3DMorphTarget12m_numAttribs(
    QQuick3DMorphTarget *self) {
  return self->m_numAttribs;
}

//  writes the data member size_t QQuick3DMorphTarget::m_numAttribs
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DMorphTarget12m_numAttribs(
    QQuick3DMorphTarget *self,
    size_t value) {
  self->m_numAttribs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QQuick3DMorphTarget *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DMorphTarget *> *ritual_list_make_QQuick3DMorphTarget_ptr() {
  return new QList<QQuick3DMorphTarget *>();
}

//  void QList<QQuick3DMorphTarget *>::append(const QQuick3DMorphTarget *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DMorphTarget_ptr(
    QList<QQuick3DMorphTarget *> *self,
    QQuick3DMorphTarget *element) {
  self->append(element);
}

//  qsizetype QList<QQuick3DMorphTarget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DMorphTarget_ptr(
    const QList<QQuick3DMorphTarget *> *self) {
  return self->size();
}

//  const QQuick3DMorphTarget * &QList<QQuick3DMorphTarget *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQuick3DMorphTarget *ritual_list_at_QQuick3DMorphTarget_ptr(
    const QList<QQuick3DMorphTarget *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuick3DMorphTarget *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DMorphTarget_ptr(
    QList<QQuick3DMorphTarget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuick3DMorphTarget *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DMorphTarget_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DMorphTarget *>>());
}

//  the QMetaSequence of QList<QQuick3DMorphTarget *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DMorphTarget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DMorphTarget *>>());
}
