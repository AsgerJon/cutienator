//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qtechnique.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qtechnique.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>
#include <Qt3DRender/Qt3DRender>

//  A Qt3DRender::QTechnique that Python can take functions over in. Every Qt3DRender::QTechnique
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QTechniqueCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QTechniqueCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QTechniqueCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QTechniqueCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QTechniqueCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QTechniqueCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QTechniqueCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QTechnique : public Qt3DRender::QTechnique {
public:
  using Qt3DRender::QTechnique::QTechnique;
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
      CuteQt3DRender_QTechniqueCall0 call = reinterpret_cast<CuteQt3DRender_QTechniqueCall0>(taken[0]);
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
      CuteQt3DRender_QTechniqueCall1 call = reinterpret_cast<CuteQt3DRender_QTechniqueCall1>(taken[1]);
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
      CuteQt3DRender_QTechniqueCall2 call = reinterpret_cast<CuteQt3DRender_QTechniqueCall2>(taken[2]);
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
      CuteQt3DRender_QTechniqueCall3 call = reinterpret_cast<CuteQt3DRender_QTechniqueCall3>(taken[3]);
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
      CuteQt3DRender_QTechniqueCall4 call = reinterpret_cast<CuteQt3DRender_QTechniqueCall4>(taken[4]);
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
      CuteQt3DRender_QTechniqueCall5 call = reinterpret_cast<CuteQt3DRender_QTechniqueCall5>(taken[5]);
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
      CuteQt3DRender_QTechniqueCall6 call = reinterpret_cast<CuteQt3DRender_QTechniqueCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QTechnique::metaObject();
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
    return Qt3DRender::QTechnique::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QTechnique::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender10QTechnique10metaObjectEv(
    const Qt3DRender::QTechnique *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QTechnique::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender10QTechnique11qt_metacastEPKc(
    Qt3DRender::QTechnique *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QTechnique::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender10QTechnique11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QTechnique *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QTechnique::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender10QTechnique2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QTechnique::tr(s, c, n));
}

//  Qt3DRender::QTechnique::QTechnique(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_ZN10Qt3DRender10QTechniqueC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QTechnique(parent);
}

//  Qt3DRender::QTechnique::~QTechnique()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QTechniqueD1Ev(Qt3DRender::QTechnique *self) {
  delete self;
}

//  void Qt3DRender::QTechnique::addFilterKey(QFilterKey *filterKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QTechnique12addFilterKeyEPNS_10QFilterKeyE(
    Qt3DRender::QTechnique *self,
    Qt3DRender::QFilterKey *filterKey) {
  self->addFilterKey(filterKey);
}

//  void Qt3DRender::QTechnique::removeFilterKey(QFilterKey *filterKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QTechnique15removeFilterKeyEPNS_10QFilterKeyE(
    Qt3DRender::QTechnique *self,
    Qt3DRender::QFilterKey *filterKey) {
  self->removeFilterKey(filterKey);
}

//  QList<QFilterKey *> Qt3DRender::QTechnique::filterKeys() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QFilterKey *> *ritual_ZNK10Qt3DRender10QTechnique10filterKeysEv(
    const Qt3DRender::QTechnique *self) {
  return new QList<Qt3DRender::QFilterKey *>(self->filterKeys());
}

//  void Qt3DRender::QTechnique::addParameter(QParameter *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QTechnique12addParameterEPNS_10QParameterE(
    Qt3DRender::QTechnique *self,
    Qt3DRender::QParameter *p) {
  self->addParameter(p);
}

//  void Qt3DRender::QTechnique::removeParameter(QParameter *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QTechnique15removeParameterEPNS_10QParameterE(
    Qt3DRender::QTechnique *self,
    Qt3DRender::QParameter *p) {
  self->removeParameter(p);
}

//  QList<QParameter *> Qt3DRender::QTechnique::parameters() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QParameter *> *ritual_ZNK10Qt3DRender10QTechnique10parametersEv(
    const Qt3DRender::QTechnique *self) {
  return new QList<Qt3DRender::QParameter *>(self->parameters());
}

//  void Qt3DRender::QTechnique::addRenderPass(QRenderPass *pass)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QTechnique13addRenderPassEPNS_11QRenderPassE(
    Qt3DRender::QTechnique *self,
    Qt3DRender::QRenderPass *pass) {
  self->addRenderPass(pass);
}

//  void Qt3DRender::QTechnique::removeRenderPass(QRenderPass *pass)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QTechnique16removeRenderPassEPNS_11QRenderPassE(
    Qt3DRender::QTechnique *self,
    Qt3DRender::QRenderPass *pass) {
  self->removeRenderPass(pass);
}

//  QList<QRenderPass *> Qt3DRender::QTechnique::renderPasses() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QRenderPass *> *ritual_ZNK10Qt3DRender10QTechnique12renderPassesEv(
    const Qt3DRender::QTechnique *self) {
  return new QList<Qt3DRender::QRenderPass *>(self->renderPasses());
}

//  QGraphicsApiFilter *Qt3DRender::QTechnique::graphicsApiFilter()
extern "C" Q_DECL_EXPORT
Qt3DRender::QGraphicsApiFilter *ritual_ZN10Qt3DRender10QTechnique17graphicsApiFilterEv(
    Qt3DRender::QTechnique *self) {
  return self->graphicsApiFilter();
}

//  const QGraphicsApiFilter *Qt3DRender::QTechnique::graphicsApiFilter()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QGraphicsApiFilter *ritual_ZNK10Qt3DRender10QTechnique17graphicsApiFilterEv(
    const Qt3DRender::QTechnique *self) {
  return self->graphicsApiFilter();
}

//  Qt3DRender::QTechnique::QTechnique(QTechniquePrivate &dd, Qt3DCore::QNode
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_ZN10Qt3DRender10QTechniqueC1ERNS_17QTechniquePrivateEPN8Qt3DCore5QNodeE(
    Qt3DRender::QTechniquePrivate *dd,
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QTechnique(*dd, parent);
}

//  QTechniquePrivate *Qt3DRender::QTechnique::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechniquePrivate *ritual_ZN10Qt3DRender10QTechnique6d_funcEv(
    Qt3DRender::QTechnique *self) {
  return self->d_func();
}

//  const QTechniquePrivate *Qt3DRender::QTechnique::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QTechniquePrivate *ritual_ZNK10Qt3DRender10QTechnique6d_funcEv(
    const Qt3DRender::QTechnique *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DRender_QTechnique, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QTechnique(
    Qt3DRender::QTechnique *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QTechnique *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QTechnique, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QTechnique() {
  return &Qt3DRender::QTechnique::staticMetaObject;
}

//  a QList<Qt3DRender::QFilterKey *> a ritual of Qt3DRender::QTechnique gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QTechnique__QList_Qt3DRender_QFilterKey(
    QList<Qt3DRender::QFilterKey *> *self) {
  delete self;
}

//  a QList<Qt3DRender::QParameter *> a ritual of Qt3DRender::QTechnique gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QTechnique__QList_Qt3DRender_QParameter(
    QList<Qt3DRender::QParameter *> *self) {
  delete self;
}

//  a QList<Qt3DRender::QRenderPass *> a ritual of Qt3DRender::QTechnique
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QTechnique__QList_Qt3DRender_QRenderPass(
    QList<Qt3DRender::QRenderPass *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<Qt3DRender::QTechnique *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QTechnique *> *ritual_list_make_Qt3DRender__QTechnique_ptr() {
  return new QList<Qt3DRender::QTechnique *>();
}

//  void QList<Qt3DRender::QTechnique *>::append(const Qt3DRender::QTechnique
//      * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QTechnique_ptr(
    QList<Qt3DRender::QTechnique *> *self,
    Qt3DRender::QTechnique *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DRender::QTechnique *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QTechnique_ptr(
    const QList<Qt3DRender::QTechnique *> *self) {
  return self->size();
}

//  const Qt3DRender::QTechnique * &QList<Qt3DRender::QTechnique
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_list_at_Qt3DRender__QTechnique_ptr(
    const QList<Qt3DRender::QTechnique *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DRender::QTechnique *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QTechnique_ptr(
    QList<Qt3DRender::QTechnique *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DRender::QTechnique *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QTechnique_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QTechnique *>>());
}

//  the QMetaSequence of QList<Qt3DRender::QTechnique *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QTechnique_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QTechnique *>>());
}
