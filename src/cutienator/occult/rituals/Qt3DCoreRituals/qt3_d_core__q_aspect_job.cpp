//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/qaspectjob.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_share_aspect_job, ritual_cute_copy_aspect_job_pointer,
//  ritual_cute_aspect_job_dependency_count and
//  ritual_cute_aspect_job_dependency_at, written by hand on 2026-12-06 and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-12: the rituals of 'addDependency' and
//  'removeDependency' take the address of a QSharedPointer<QAspectJob>,
//  or none, as the class file hands it over, and give Qt a QWeakPointer
//  made of it (a QWeakPointer read at that address took the job for its
//  count of references); written by hand and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-22: ritual_cute_share_aspect_job takes no
//  function to call as well (the ledger's P208).
#include <Qt3DCore/qaspectjob.h>
#include <cstring>
#include <vector>
#include <QtCore/QWeakPointer>
#include <Qt3DCore/Qt3DCore>

//  A Qt3DCore::QAspectJob that Python can take functions over in. Every Qt3DCore::QAspectJob
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QAspectJobCall0)(const void *, int *);
typedef void (*CuteQt3DCore_QAspectJobCall1)(const void *, Qt3DCore::QAspectEngine *, int *);
typedef bool (*CuteQt3DCore_QAspectJobCall2)(const void *, int *);
class CuteQt3DCore_QAspectJob : public Qt3DCore::QAspectJob {
public:
  using Qt3DCore::QAspectJob::QAspectJob;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore10QAspectJob3runEv")) {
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

  //  void Qt3DCore::QAspectJob::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QAspectJobCall0 call = reinterpret_cast<CuteQt3DCore_QAspectJobCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void Qt3DCore::QAspectJob::postFrame(QAspectEngine *aspectEngine)
  void postFrame(Qt3DCore::QAspectEngine *aspectEngine) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QAspectJobCall1 call = reinterpret_cast<CuteQt3DCore_QAspectJobCall1>(taken[1]);
      call(this, aspectEngine, &handled);
      if (handled) return;
    }
    Qt3DCore::QAspectJob::postFrame(aspectEngine);
  }

  //  bool Qt3DCore::QAspectJob::isRequired()
  bool isRequired() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_QAspectJobCall2 call = reinterpret_cast<CuteQt3DCore_QAspectJobCall2>(taken[2]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DCore::QAspectJob::isRequired();
  }
};

//  Qt3DCore::QAspectJob::QAspectJob()
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectJob *ritual_ZN8Qt3DCore10QAspectJobC1Ev() {
  return new CuteQt3DCore_QAspectJob();
}

//  Qt3DCore::QAspectJob::~QAspectJob()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore10QAspectJobD1Ev(Qt3DCore::QAspectJob *self) {
  delete self;
}

//  void Qt3DCore::QAspectJob::addDependency(QWeakPointer<QAspectJob>
//      dependency)
//  Rewritten by hand on 2026-12-12: takes the address of the
//  QSharedPointer<QAspectJob> copy the class file hands over, or none for
//  None, and hands Qt a QWeakPointer made of it, as SmartPointerExpert
//  writes a weak pointer taken.
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore10QAspectJob13addDependencyE12QWeakPointerIS0_E(
    Qt3DCore::QAspectJob *self,
    const QSharedPointer<Qt3DCore::QAspectJob> *dependency) {
  self->addDependency(
      dependency ? QWeakPointer<Qt3DCore::QAspectJob>(*dependency)
                 : QWeakPointer<Qt3DCore::QAspectJob>());
}

//  void Qt3DCore::QAspectJob::removeDependency(QWeakPointer<QAspectJob>
//      dependency)
//  Rewritten by hand on 2026-12-12, as the ritual of 'addDependency'.
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore10QAspectJob16removeDependencyE12QWeakPointerIS0_E(
    Qt3DCore::QAspectJob *self,
    const QSharedPointer<Qt3DCore::QAspectJob> *dependency) {
  self->removeDependency(
      dependency ? QWeakPointer<Qt3DCore::QAspectJob>(*dependency)
                 : QWeakPointer<Qt3DCore::QAspectJob>());
}

//  const std::vector<QWeakPointer<QAspectJob>>
//      &Qt3DCore::QAspectJob::dependencies() const
extern "C" Q_DECL_EXPORT
const std::vector<QWeakPointer<Qt3DCore::QAspectJob>> *ritual_ZNK8Qt3DCore10QAspectJob12dependenciesEv(
    const Qt3DCore::QAspectJob *self) {
  return &(self->dependencies());
}

//  void Qt3DCore::QAspectJob::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore10QAspectJob3runEv(Qt3DCore::QAspectJob *self) {
  self->run();
}

//  void Qt3DCore::QAspectJob::postFrame(QAspectEngine *aspectEngine)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore10QAspectJob9postFrameEPNS_13QAspectEngineE(
    Qt3DCore::QAspectJob *self,
    Qt3DCore::QAspectEngine *aspectEngine) {
  self->postFrame(aspectEngine);
}

//  bool Qt3DCore::QAspectJob::isRequired()
extern "C" Q_DECL_EXPORT
bool ritual_ZN8Qt3DCore10QAspectJob10isRequiredEv(
    Qt3DCore::QAspectJob *self) {
  return self->isRequired();
}




//  a Python function taken by a CuteQt3DCore_QAspectJob, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QAspectJob(
    Qt3DCore::QAspectJob *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QAspectJob *>(self)->take(key, call);
}

//  void Qt3DCore::QAspectJob::postFrame(QAspectEngine *aspectEngine)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore10QAspectJob9postFrameEPNS_13QAspectEngineE(
    Qt3DCore::QAspectJob *self,
    Qt3DCore::QAspectEngine *aspectEngine) {
  self->Qt3DCore::QAspectJob::postFrame(aspectEngine);
}

//  bool Qt3DCore::QAspectJob::isRequired()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN8Qt3DCore10QAspectJob10isRequiredEv(
    Qt3DCore::QAspectJob *self) {
  return self->Qt3DCore::QAspectJob::isRequired();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.



//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a QSharedPointer<Qt3DCore::QAspectJob> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectJob *ritual_get_Qt3DCore_QAspectJob__qsp_Qt3DCore_QAspectJob(
    QSharedPointer<Qt3DCore::QAspectJob> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DCore::QAspectJob> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QAspectJob> *ritual_share_Qt3DCore_QAspectJob__qsp_Qt3DCore_QAspectJob(
    Qt3DCore::QAspectJob *self) {
  return new QSharedPointer<Qt3DCore::QAspectJob>(self);
}

//  a QSharedPointer<Qt3DCore::QAspectJob> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QAspectJob__qsp_Qt3DCore_QAspectJob(
    QSharedPointer<Qt3DCore::QAspectJob> *self) {
  delete self;
}

//  Written by hand on 2026-12-06, for QAspectJob._shareAspectJob: a
//  QAspectJobPtr, the QSharedPointer<QAspectJob> Qt's functions take, made
//  of a job Python made, of a class of the program. Its deleter removes
//  nothing: it tells Python, by the function of C 'letGo', that the last
//  copy of this pointer is gone, so Python lets go of the cute job it held
//  for as long as Qt might call its 'run'. The C++ job is not removed, as
//  Python never removes a C++ QAspectJob: so two pointers made of one job
//  never remove it twice. No job gives a pointer to none. Without a 'letGo'
//  (since 2026-12-22, the ledger's P208) nobody is told: such a pointer is
//  the one the cute job holds itself, for the weak pointers other jobs
//  wait for it by; see QAspectJob._shareAnew.
typedef void (*CuteAspectJobLetGo)(Qt3DCore::QAspectJob *);

extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QAspectJob> *ritual_cute_share_aspect_job(
    Qt3DCore::QAspectJob *job,
    void *letGo) {
  if (job == nullptr)
    return new QSharedPointer<Qt3DCore::QAspectJob>();
  const CuteAspectJobLetGo call =
      reinterpret_cast<CuteAspectJobLetGo>(letGo);
  return new QSharedPointer<Qt3DCore::QAspectJob>(
      job, [call](Qt3DCore::QAspectJob *gone) {
        if (call)
          call(gone);
      });
}

//  Written by hand on 2026-12-06, for QAspectJob._shareAspectJob: a new
//  copy of a QSharedPointer<QAspectJob> a cute job holds, as Qt gave it,
//  for a call that hands it to Qt; Python removes the copy after the call.
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QAspectJob> *ritual_cute_copy_aspect_job_pointer(
    const QSharedPointer<Qt3DCore::QAspectJob> *held) {
  return new QSharedPointer<Qt3DCore::QAspectJob>(*held);
}

//  Written by hand on 2026-12-06, for QAspectJob.dependencies: how many
//  weak pointers the std::vector Qt's 'dependencies()' gives holds.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_aspect_job_dependency_count(
    const Qt3DCore::QAspectJob *self) {
  return qsizetype(self->dependencies().size());
}

//  Written by hand on 2026-12-06, for QAspectJob.dependencies: the job one
//  weak pointer of 'dependencies()' points at, as a new strong
//  QSharedPointer<QAspectJob> Python holds, so the job lives as long as
//  Python holds it. A job that is gone already gives a pointer to none.
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QAspectJob> *ritual_cute_aspect_job_dependency_at(
    const Qt3DCore::QAspectJob *self,
    qsizetype index) {
  return new QSharedPointer<Qt3DCore::QAspectJob>(
      self->dependencies().at(std::size_t(index)).toStrongRef());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QAspectJob, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QAspectJob() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QAspectJob>());
}
