//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/qnode.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteSetParentOfNode', 'setParent', written by hand on 2026-12-24, and
//  'CuteQt3DCore_QNode', 'CutePlacedQt3DCore_QNode',
//  'ritual_cute_placed_size_Qt3DCore_QNode',
//  'ritual_cute_place_Qt3DCore_QNode', written by hand on 2026-12-24, and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <Qt3DCore/qnode.h>
#include <QtCore/qstring.h>
#include <Qt3DCore/qnodeid.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <Qt3DCore/Qt3DCore>

//  Of cute_components_leave.cpp.
void cuteSetParentOfNode(Qt3DCore::QNode *node, Qt3DCore::QNode *parent);

//  A Qt3DCore::QNode that Python can take functions over in. Every Qt3DCore::QNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QNodeCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DCore_QNodeCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QNodeCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QNodeCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QNodeCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QNodeCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DCore_QNodeCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DCore_QNode : public Qt3DCore::QNode {
public:
  using Qt3DCore::QNode::QNode;
  void *taken[7] = {};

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
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QNodeCall0 call = reinterpret_cast<CuteQt3DCore_QNodeCall0>(taken[0]);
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
      CuteQt3DCore_QNodeCall1 call = reinterpret_cast<CuteQt3DCore_QNodeCall1>(taken[1]);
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
      CuteQt3DCore_QNodeCall2 call = reinterpret_cast<CuteQt3DCore_QNodeCall2>(taken[2]);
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
      CuteQt3DCore_QNodeCall3 call = reinterpret_cast<CuteQt3DCore_QNodeCall3>(taken[3]);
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
      CuteQt3DCore_QNodeCall4 call = reinterpret_cast<CuteQt3DCore_QNodeCall4>(taken[4]);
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
      CuteQt3DCore_QNodeCall5 call = reinterpret_cast<CuteQt3DCore_QNodeCall5>(taken[5]);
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
      CuteQt3DCore_QNodeCall6 call = reinterpret_cast<CuteQt3DCore_QNodeCall6>(taken[6]);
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
    return Qt3DCore::QNode::metaObject();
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
    return Qt3DCore::QNode::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DCore::QNode::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK8Qt3DCore5QNode10metaObjectEv(
    const Qt3DCore::QNode *self) {
  return self->metaObject();
}

//  void *Qt3DCore::QNode::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore5QNode11qt_metacastEPKc(
    Qt3DCore::QNode *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DCore::QNode::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8Qt3DCore5QNode11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DCore::QNode *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DCore::QNode::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN8Qt3DCore5QNode2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DCore::QNode::tr(s, c, n));
}

//  Qt3DCore::QNode::QNode(QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_ZN8Qt3DCore5QNodeC1EPS0_(Qt3DCore::QNode *parent) {
  return new CuteQt3DCore_QNode(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQt3DCore_QNode final : public CuteQt3DCore_QNode {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQt3DCore_QNode(CuteEnd end)
      : CuteQt3DCore_QNode(static_cast<Qt3DCore::QNode *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQt3DCore_QNode() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_Qt3DCore_QNode(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQt3DCore_QNode));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_cute_place_Qt3DCore_QNode(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQt3DCore_QNode(
      reinterpret_cast<CutePlacedQt3DCore_QNode::CuteEnd>(end));
}

//  Qt3DCore::QNode::~QNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5QNodeD1Ev(Qt3DCore::QNode *self) {
  delete self;
}

//  QNodeId Qt3DCore::QNode::id() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK8Qt3DCore5QNode2idEv(
    const Qt3DCore::QNode *self) {
  return new Qt3DCore::QNodeId(self->id());
}

//  QNode *Qt3DCore::QNode::parentNode() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_ZNK8Qt3DCore5QNode10parentNodeEv(
    const Qt3DCore::QNode *self) {
  return self->parentNode();
}

//  bool Qt3DCore::QNode::notificationsBlocked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore5QNode20notificationsBlockedEv(
    const Qt3DCore::QNode *self) {
  return self->notificationsBlocked();
}

//  bool Qt3DCore::QNode::blockNotifications(bool block)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8Qt3DCore5QNode18blockNotificationsEb(
    Qt3DCore::QNode *self,
    bool block) {
  return self->blockNotifications(block);
}

//  QNodeVector Qt3DCore::QNode::childNodes() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeVector *ritual_ZNK8Qt3DCore5QNode10childNodesEv(
    const Qt3DCore::QNode *self) {
  return new Qt3DCore::QNodeVector(self->childNodes());
}

//  bool Qt3DCore::QNode::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore5QNode9isEnabledEv(const Qt3DCore::QNode *self) {
  return self->isEnabled();
}

//  void Qt3DCore::QNode::setParent(QNode *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5QNode9setParentEPS0_(
    Qt3DCore::QNode *self,
    Qt3DCore::QNode *parent) {
  cuteSetParentOfNode(self, parent);
}

//  void Qt3DCore::QNode::setEnabled(bool isEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5QNode10setEnabledEb(
    Qt3DCore::QNode *self,
    bool isEnabled) {
  self->setEnabled(isEnabled);
}

//  void Qt3DCore::QNode::parentChanged(QObject *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5QNode13parentChangedEP7QObject(
    Qt3DCore::QNode *self,
    QObject *parent) {
  self->parentChanged(parent);
}

//  void Qt3DCore::QNode::enabledChanged(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5QNode14enabledChangedEb(
    Qt3DCore::QNode *self,
    bool enabled) {
  self->enabledChanged(enabled);
}

//  void Qt3DCore::QNode::nodeDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5QNode13nodeDestroyedEv(Qt3DCore::QNode *self) {
  self->nodeDestroyed();
}




//  a Python function taken by a CuteQt3DCore_QNode, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QNode(
    Qt3DCore::QNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QNode *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DCore::QNode, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DCore_QNode() {
  return &Qt3DCore::QNode::staticMetaObject;
}

//  a Qt3DCore::QNodeVector a ritual of Qt3DCore::QNode gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QNode__Qt3DCore_QNodeVector(
    Qt3DCore::QNodeVector *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<Qt3DCore::QNode *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNode *> *ritual_list_make_Qt3DCore__QNode_ptr() {
  return new QList<Qt3DCore::QNode *>();
}

//  void QList<Qt3DCore::QNode *>::append(const Qt3DCore::QNode * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DCore__QNode_ptr(
    QList<Qt3DCore::QNode *> *self,
    Qt3DCore::QNode *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DCore::QNode *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DCore__QNode_ptr(
    const QList<Qt3DCore::QNode *> *self) {
  return self->size();
}

//  const Qt3DCore::QNode * &QList<Qt3DCore::QNode *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_list_at_Qt3DCore__QNode_ptr(
    const QList<Qt3DCore::QNode *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DCore::QNode *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DCore__QNode_ptr(QList<Qt3DCore::QNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DCore::QNode *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DCore__QNode_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DCore::QNode *>>());
}

//  the QMetaSequence of QList<Qt3DCore::QNode *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DCore__QNode_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DCore::QNode *>>());
}
