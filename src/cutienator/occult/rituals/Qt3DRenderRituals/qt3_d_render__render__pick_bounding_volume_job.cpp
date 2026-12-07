//  Written by hand on 2026-11-25 from
//  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumejob_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Not written: the destructor (Qt declares none), 'hoveredPickers' (it
//  gives a QList) and 'dispatchPickEvents' (it takes a std::vector).
//  'PickBoundingVolumeJobPrivate' is named in full, as Qt declares it
//  in Qt3DRender::Render.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/private/pickboundingvolumejob_p.h>
#include <cstring>

//  A Qt3DRender::Render::PickBoundingVolumeJob that Python can take
//  functions over in. Every Qt3DRender::Render::PickBoundingVolumeJob
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQt3DRender_Render_PickBoundingVolumeJobCall0)(const void *, int *);
typedef void (*CuteQt3DRender_Render_PickBoundingVolumeJobCall1)(const void *, Qt3DCore::QAspectEngine *, int *);
typedef bool (*CuteQt3DRender_Render_PickBoundingVolumeJobCall2)(const void *, int *);
class CuteQt3DRender_Render_PickBoundingVolumeJob : public Qt3DRender::Render::PickBoundingVolumeJob {
public:
  using Qt3DRender::Render::PickBoundingVolumeJob::PickBoundingVolumeJob;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender6Render21PickBoundingVolumeJob9runHelperEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore10QAspectJob9postFrameEPNS_13QAspectEngineE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore10QAspectJob10isRequiredEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  bool Qt3DRender::Render::PickBoundingVolumeJob::runHelper()
  bool runHelper() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_PickBoundingVolumeJobCall0 call = reinterpret_cast<CuteQt3DRender_Render_PickBoundingVolumeJobCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DRender::Render::PickBoundingVolumeJob::runHelper();
  }

  //  void Qt3DCore::QAspectJob::postFrame(QAspectEngine *aspectEngine)
  void postFrame(Qt3DCore::QAspectEngine *aspectEngine) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_Render_PickBoundingVolumeJobCall1 call = reinterpret_cast<CuteQt3DRender_Render_PickBoundingVolumeJobCall1>(taken[1]);
      call(this, aspectEngine, &handled);
      if (handled) return;
    }
    Qt3DCore::QAspectJob::postFrame(aspectEngine);
  }

  //  bool Qt3DCore::QAspectJob::isRequired()
  bool isRequired() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_Render_PickBoundingVolumeJobCall2 call = reinterpret_cast<CuteQt3DRender_Render_PickBoundingVolumeJobCall2>(taken[2]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DCore::QAspectJob::isRequired();
  }
};

//  Qt3DRender::Render::PickBoundingVolumeJob::PickBoundingVolumeJob()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickBoundingVolumeJob *ritual_ZN10Qt3DRender6Render21PickBoundingVolumeJobC1Ev() {
  return new CuteQt3DRender_Render_PickBoundingVolumeJob();
}

//  void Qt3DRender::Render::PickBoundingVolumeJob::setRoot(Entity *root)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PickBoundingVolumeJob7setRootEPNS0_6EntityE(
    Qt3DRender::Render::PickBoundingVolumeJob *self,
    Qt3DRender::Render::Entity *root) {
  self->setRoot(root);
}

//  bool Qt3DRender::Render::PickBoundingVolumeJob::processMouseEvent(QObject
//      *object, QMouseEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render21PickBoundingVolumeJob17processMouseEventEP7QObjectP11QMouseEvent(
    Qt3DRender::Render::PickBoundingVolumeJob *self,
    QObject *object,
    QMouseEvent *event) {
  return self->processMouseEvent(object, event);
}

//  void Qt3DRender::Render::PickBoundingVolumeJob::markPickersDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PickBoundingVolumeJob16markPickersDirtyEv(
    Qt3DRender::Render::PickBoundingVolumeJob *self) {
  self->markPickersDirty();
}

//  bool Qt3DRender::Render::PickBoundingVolumeJob::pickersDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render21PickBoundingVolumeJob12pickersDirtyEv(
    const Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return self->pickersDirty();
}

//  HObjectPicker
//      Qt3DRender::Render::PickBoundingVolumeJob::currentPicker() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::HObjectPicker *ritual_ZNK10Qt3DRender6Render21PickBoundingVolumeJob13currentPickerEv(
    const Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return new Qt3DRender::Render::HObjectPicker(self->currentPicker());
}

//  void Qt3DRender::Render::PickBoundingVolumeJob::processPickEvent(const
//      PickingUtils::PickConfiguration &pickConfiguration, QObject *object,
//      const QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PickBoundingVolumeJob16processPickEventERKNS0_12PickingUtils17PickConfigurationEP7QObjectPK11QMouseEvent(
    Qt3DRender::Render::PickBoundingVolumeJob *self,
    const Qt3DRender::Render::PickingUtils::PickConfiguration *pickConfiguration,
    QObject *object,
    const QMouseEvent *event) {
  self->processPickEvent(*pickConfiguration, object, event);
}

//  void
//      Qt3DRender::Render::PickBoundingVolumeJob::clearPreviouslyHoveredPickers()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PickBoundingVolumeJob29clearPreviouslyHoveredPickersEv(
    Qt3DRender::Render::PickBoundingVolumeJob *self) {
  self->clearPreviouslyHoveredPickers();
}

//  Qt3DRender::Render::PickBoundingVolumeJobPrivate
//      *Qt3DRender::Render::PickBoundingVolumeJob::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickBoundingVolumeJobPrivate *ritual_ZN10Qt3DRender6Render21PickBoundingVolumeJob6d_funcEv(
    Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return self->d_func();
}

//  const Qt3DRender::Render::PickBoundingVolumeJobPrivate
//      *Qt3DRender::Render::PickBoundingVolumeJob::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::Render::PickBoundingVolumeJobPrivate *ritual_ZNK10Qt3DRender6Render21PickBoundingVolumeJob6d_funcEv(
    const Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return self->d_func();
}

//  a Python function taken by a
//      CuteQt3DRender_Render_PickBoundingVolumeJob, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_PickBoundingVolumeJob(
    Qt3DRender::Render::PickBoundingVolumeJob *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_PickBoundingVolumeJob *>(self)->take(key, call);
}

//  bool Qt3DRender::Render::PickBoundingVolumeJob::runHelper()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10Qt3DRender6Render21PickBoundingVolumeJob9runHelperEv(
    Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return self->Qt3DRender::Render::PickBoundingVolumeJob::runHelper();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  reads the data member bool
//      Qt3DRender::Render::PickBoundingVolumeJob::m_pickersDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render21PickBoundingVolumeJob14m_pickersDirty(
    Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return self->m_pickersDirty;
}

//  writes the data member bool
//      Qt3DRender::Render::PickBoundingVolumeJob::m_pickersDirty
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21PickBoundingVolumeJob14m_pickersDirty(
    Qt3DRender::Render::PickBoundingVolumeJob *self,
    bool value) {
  self->m_pickersDirty = value;
}

//  reads the data member bool
//      Qt3DRender::Render::PickBoundingVolumeJob::m_oneHoverAtLeast
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render21PickBoundingVolumeJob17m_oneHoverAtLeast(
    Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return self->m_oneHoverAtLeast;
}

//  writes the data member bool
//      Qt3DRender::Render::PickBoundingVolumeJob::m_oneHoverAtLeast
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21PickBoundingVolumeJob17m_oneHoverAtLeast(
    Qt3DRender::Render::PickBoundingVolumeJob *self,
    bool value) {
  self->m_oneHoverAtLeast = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::PickBoundingVolumeJob::m_currentViewport
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render21PickBoundingVolumeJob17m_currentViewport(
    Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return &self->m_currentViewport;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::PickBoundingVolumeJob::m_currentViewport
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21PickBoundingVolumeJob17m_currentViewport(
    Qt3DRender::Render::PickBoundingVolumeJob *self,
    const Qt3DCore::QNodeId *value) {
  self->m_currentViewport = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  bool Qt3DRender::Render::PickBoundingVolumeJob::runHelper()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render21PickBoundingVolumeJob9runHelperEv(
    Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return self->runHelper();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<HObjectPicker>
//      Qt3DRender::Render::PickBoundingVolumeJob::hoveredPickers() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::Render::HObjectPicker> *ritual_ZNK10Qt3DRender6Render21PickBoundingVolumeJob14hoveredPickersEv(
    const Qt3DRender::Render::PickBoundingVolumeJob *self) {
  return new QList<Qt3DRender::Render::HObjectPicker>(
      self->hoveredPickers());
}

//  void Qt3DRender::Render::PickBoundingVolumeJob::dispatchPickEvents(const
//      QMouseEvent *event, const PickingUtils::HitList &sphereHits,
//      QPickEvent::Buttons eventButton, int eventButtons, int
//      eventModifiers, bool allHitsRequested, Qt3DCore::QNodeId
//      viewportNodeId)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PickBoundingVolumeJob18dispatchPickEventsEPK11QMouseEventRKSt6vectorINS_10RayCasting21QCollisionQueryResult3HitESaIS8_EENS_10QPickEvent7ButtonsEiibN8Qt3DCore7QNodeIdE(
    Qt3DRender::Render::PickBoundingVolumeJob *self,
    const QMouseEvent *event,
    const Qt3DRender::Render::PickingUtils::HitList *sphereHits,
    Qt3DRender::QPickEvent::Buttons eventButton,
    int eventButtons,
    int eventModifiers,
    bool allHitsRequested,
    const Qt3DCore::QNodeId *viewportNodeId) {
  self->dispatchPickEvents(
      event,
      *sphereHits,
      eventButton,
      eventButtons,
      eventModifiers,
      allHitsRequested,
      *viewportNodeId);
}

//  a Qt3DRender::Render::HObjectPicker a ritual of
//      Qt3DRender::Render::PickBoundingVolumeJob gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_PickBoundingVolumeJob__Qt3DRender_Render_HObjectPicker(
    Qt3DRender::Render::HObjectPicker *self) {
  delete self;
}

//  a QList<Qt3DRender::Render::HObjectPicker> a ritual of
//      Qt3DRender::Render::PickBoundingVolumeJob gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_PickBoundingVolumeJob__QList_Qt3DRender_Render_HObjectPicker(
    QList<Qt3DRender::Render::HObjectPicker> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::PickBoundingVolumeJob, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_PickBoundingVolumeJob() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::PickBoundingVolumeJob>());
}
