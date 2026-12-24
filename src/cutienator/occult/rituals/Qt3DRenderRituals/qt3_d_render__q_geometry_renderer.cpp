//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qgeometryrenderer.h, Qt 6.12.0. Changes made here are lost,
//  save 'CuteQt3DRender_QGeometryRenderer',
//  'CutePlacedQt3DRender_QGeometryRenderer',
//  'ritual_cute_placed_size_Qt3DRender_QGeometryRenderer',
//  'ritual_cute_place_Qt3DRender_QGeometryRenderer', written by hand on
//  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <Qt3DRender/qgeometryrenderer.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DRender::QGeometryRenderer that Python can take functions over in. Every Qt3DRender::QGeometryRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QGeometryRendererCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QGeometryRendererCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryRendererCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryRendererCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryRendererCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryRendererCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QGeometryRendererCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QGeometryRenderer : public Qt3DRender::QGeometryRenderer {
public:
  using Qt3DRender::QGeometryRenderer::QGeometryRenderer;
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
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryRendererCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryRendererCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryRendererCall1 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryRendererCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryRendererCall2 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryRendererCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryRendererCall3 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryRendererCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryRendererCall4 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryRendererCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryRendererCall5 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryRendererCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DRender_QGeometryRendererCall6 cuteCall = reinterpret_cast<CuteQt3DRender_QGeometryRendererCall6>(taken[6]);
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
    return Qt3DRender::QGeometryRenderer::metaObject();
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
    return Qt3DRender::QGeometryRenderer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QGeometryRenderer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender17QGeometryRenderer10metaObjectEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QGeometryRenderer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender17QGeometryRenderer11qt_metacastEPKc(
    Qt3DRender::QGeometryRenderer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QGeometryRenderer::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender17QGeometryRenderer11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QGeometryRenderer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QGeometryRenderer::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender17QGeometryRenderer2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QGeometryRenderer::tr(s, c, n));
}

//  Qt3DRender::QGeometryRenderer::QGeometryRenderer(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer *ritual_ZN10Qt3DRender17QGeometryRendererC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QGeometryRenderer(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQt3DRender_QGeometryRenderer final : public CuteQt3DRender_QGeometryRenderer {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQt3DRender_QGeometryRenderer(CuteEnd end)
      : CuteQt3DRender_QGeometryRenderer(static_cast<Qt3DCore::QNode *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQt3DRender_QGeometryRenderer() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_Qt3DRender_QGeometryRenderer(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQt3DRender_QGeometryRenderer));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer *ritual_cute_place_Qt3DRender_QGeometryRenderer(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQt3DRender_QGeometryRenderer(
      reinterpret_cast<CutePlacedQt3DRender_QGeometryRenderer::CuteEnd>(end));
}

//  Qt3DRender::QGeometryRenderer::~QGeometryRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRendererD1Ev(
    Qt3DRender::QGeometryRenderer *self) {
  delete self;
}

//  int Qt3DRender::QGeometryRenderer::instanceCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender17QGeometryRenderer13instanceCountEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->instanceCount();
}

//  int Qt3DRender::QGeometryRenderer::vertexCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender17QGeometryRenderer11vertexCountEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->vertexCount();
}

//  int Qt3DRender::QGeometryRenderer::indexOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender17QGeometryRenderer11indexOffsetEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->indexOffset();
}

//  int Qt3DRender::QGeometryRenderer::firstInstance() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender17QGeometryRenderer13firstInstanceEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->firstInstance();
}

//  int Qt3DRender::QGeometryRenderer::firstVertex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender17QGeometryRenderer11firstVertexEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->firstVertex();
}

//  int Qt3DRender::QGeometryRenderer::indexBufferByteOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender17QGeometryRenderer21indexBufferByteOffsetEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->indexBufferByteOffset();
}

//  int Qt3DRender::QGeometryRenderer::restartIndexValue() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender17QGeometryRenderer17restartIndexValueEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->restartIndexValue();
}

//  int Qt3DRender::QGeometryRenderer::verticesPerPatch() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender17QGeometryRenderer16verticesPerPatchEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->verticesPerPatch();
}

//  bool Qt3DRender::QGeometryRenderer::primitiveRestartEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender17QGeometryRenderer23primitiveRestartEnabledEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->primitiveRestartEnabled();
}

//  Qt3DCore::QGeometry *Qt3DRender::QGeometryRenderer::geometry() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometry *ritual_ZNK10Qt3DRender17QGeometryRenderer8geometryEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->geometry();
}

//  PrimitiveType Qt3DRender::QGeometryRenderer::primitiveType() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer::PrimitiveType ritual_ZNK10Qt3DRender17QGeometryRenderer13primitiveTypeEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->primitiveType();
}

//  float Qt3DRender::QGeometryRenderer::sortIndex() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender17QGeometryRenderer9sortIndexEv(
    const Qt3DRender::QGeometryRenderer *self) {
  return self->sortIndex();
}

//  void Qt3DRender::QGeometryRenderer::setInstanceCount(int instanceCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer16setInstanceCountEi(
    Qt3DRender::QGeometryRenderer *self,
    int instanceCount) {
  self->setInstanceCount(instanceCount);
}

//  void Qt3DRender::QGeometryRenderer::setVertexCount(int vertexCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer14setVertexCountEi(
    Qt3DRender::QGeometryRenderer *self,
    int vertexCount) {
  self->setVertexCount(vertexCount);
}

//  void Qt3DRender::QGeometryRenderer::setIndexOffset(int indexOffset)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer14setIndexOffsetEi(
    Qt3DRender::QGeometryRenderer *self,
    int indexOffset) {
  self->setIndexOffset(indexOffset);
}

//  void Qt3DRender::QGeometryRenderer::setFirstInstance(int firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer16setFirstInstanceEi(
    Qt3DRender::QGeometryRenderer *self,
    int firstInstance) {
  self->setFirstInstance(firstInstance);
}

//  void Qt3DRender::QGeometryRenderer::setFirstVertex(int firstVertex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer14setFirstVertexEi(
    Qt3DRender::QGeometryRenderer *self,
    int firstVertex) {
  self->setFirstVertex(firstVertex);
}

//  void Qt3DRender::QGeometryRenderer::setIndexBufferByteOffset(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer24setIndexBufferByteOffsetEi(
    Qt3DRender::QGeometryRenderer *self,
    int offset) {
  self->setIndexBufferByteOffset(offset);
}

//  void Qt3DRender::QGeometryRenderer::setRestartIndexValue(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer20setRestartIndexValueEi(
    Qt3DRender::QGeometryRenderer *self,
    int index) {
  self->setRestartIndexValue(index);
}

//  void Qt3DRender::QGeometryRenderer::setVerticesPerPatch(int
//      verticesPerPatch)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer19setVerticesPerPatchEi(
    Qt3DRender::QGeometryRenderer *self,
    int verticesPerPatch) {
  self->setVerticesPerPatch(verticesPerPatch);
}

//  void Qt3DRender::QGeometryRenderer::setPrimitiveRestartEnabled(bool
//      enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer26setPrimitiveRestartEnabledEb(
    Qt3DRender::QGeometryRenderer *self,
    bool enabled) {
  self->setPrimitiveRestartEnabled(enabled);
}

//  void Qt3DRender::QGeometryRenderer::setGeometry(Qt3DCore::QGeometry
//      *geometry)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer11setGeometryEPN8Qt3DCore9QGeometryE(
    Qt3DRender::QGeometryRenderer *self,
    Qt3DCore::QGeometry *geometry) {
  self->setGeometry(geometry);
}

//  void Qt3DRender::QGeometryRenderer::setPrimitiveType(PrimitiveType
//      primitiveType)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer16setPrimitiveTypeENS0_13PrimitiveTypeE(
    Qt3DRender::QGeometryRenderer *self,
    Qt3DRender::QGeometryRenderer::PrimitiveType primitiveType) {
  self->setPrimitiveType(primitiveType);
}

//  void Qt3DRender::QGeometryRenderer::setSortIndex(float sortIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer12setSortIndexEf(
    Qt3DRender::QGeometryRenderer *self,
    float sortIndex) {
  self->setSortIndex(sortIndex);
}

//  void Qt3DRender::QGeometryRenderer::instanceCountChanged(int
//      instanceCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer20instanceCountChangedEi(
    Qt3DRender::QGeometryRenderer *self,
    int instanceCount) {
  self->instanceCountChanged(instanceCount);
}

//  void Qt3DRender::QGeometryRenderer::vertexCountChanged(int vertexCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer18vertexCountChangedEi(
    Qt3DRender::QGeometryRenderer *self,
    int vertexCount) {
  self->vertexCountChanged(vertexCount);
}

//  void Qt3DRender::QGeometryRenderer::indexOffsetChanged(int indexOffset)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer18indexOffsetChangedEi(
    Qt3DRender::QGeometryRenderer *self,
    int indexOffset) {
  self->indexOffsetChanged(indexOffset);
}

//  void Qt3DRender::QGeometryRenderer::firstInstanceChanged(int
//      firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer20firstInstanceChangedEi(
    Qt3DRender::QGeometryRenderer *self,
    int firstInstance) {
  self->firstInstanceChanged(firstInstance);
}

//  void Qt3DRender::QGeometryRenderer::firstVertexChanged(int firstVertex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer18firstVertexChangedEi(
    Qt3DRender::QGeometryRenderer *self,
    int firstVertex) {
  self->firstVertexChanged(firstVertex);
}

//  void Qt3DRender::QGeometryRenderer::indexBufferByteOffsetChanged(int
//      offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer28indexBufferByteOffsetChangedEi(
    Qt3DRender::QGeometryRenderer *self,
    int offset) {
  self->indexBufferByteOffsetChanged(offset);
}

//  void Qt3DRender::QGeometryRenderer::restartIndexValueChanged(int
//      restartIndexValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer24restartIndexValueChangedEi(
    Qt3DRender::QGeometryRenderer *self,
    int restartIndexValue) {
  self->restartIndexValueChanged(restartIndexValue);
}

//  void Qt3DRender::QGeometryRenderer::verticesPerPatchChanged(int
//      verticesPerPatch)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer23verticesPerPatchChangedEi(
    Qt3DRender::QGeometryRenderer *self,
    int verticesPerPatch) {
  self->verticesPerPatchChanged(verticesPerPatch);
}

//  void Qt3DRender::QGeometryRenderer::primitiveRestartEnabledChanged(bool
//      primitiveRestartEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer30primitiveRestartEnabledChangedEb(
    Qt3DRender::QGeometryRenderer *self,
    bool primitiveRestartEnabled) {
  self->primitiveRestartEnabledChanged(primitiveRestartEnabled);
}

//  void Qt3DRender::QGeometryRenderer::geometryChanged(Qt3DCore::QGeometry
//      *geometry)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer15geometryChangedEPN8Qt3DCore9QGeometryE(
    Qt3DRender::QGeometryRenderer *self,
    Qt3DCore::QGeometry *geometry) {
  self->geometryChanged(geometry);
}

//  void Qt3DRender::QGeometryRenderer::primitiveTypeChanged(PrimitiveType
//      primitiveType)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer20primitiveTypeChangedENS0_13PrimitiveTypeE(
    Qt3DRender::QGeometryRenderer *self,
    Qt3DRender::QGeometryRenderer::PrimitiveType primitiveType) {
  self->primitiveTypeChanged(primitiveType);
}

//  void Qt3DRender::QGeometryRenderer::sortIndexChanged(float sortIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QGeometryRenderer16sortIndexChangedEf(
    Qt3DRender::QGeometryRenderer *self,
    float sortIndex) {
  self->sortIndexChanged(sortIndex);
}

//  a Python function taken by a CuteQt3DRender_QGeometryRenderer, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QGeometryRenderer(
    Qt3DRender::QGeometryRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QGeometryRenderer *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QGeometryRenderer, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QGeometryRenderer() {
  return &Qt3DRender::QGeometryRenderer::staticMetaObject;
}
