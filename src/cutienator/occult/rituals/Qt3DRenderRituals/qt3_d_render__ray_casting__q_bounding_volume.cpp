//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qboundingvolume_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qboundingvolume_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qray3d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A Qt3DRender::RayCasting::QBoundingVolume that Python can take functions over in. Every Qt3DRender::RayCasting::QBoundingVolume
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const Qt3DCore::QNodeId * (*CuteQt3DRender_RayCasting_QBoundingVolumeCall0)(const void *, int *);
typedef bool (*CuteQt3DRender_RayCasting_QBoundingVolumeCall1)(const void *, const Qt3DRender::RayCasting::QRay3D *, Vector3D *, Vector3D *, int *);
typedef int (*CuteQt3DRender_RayCasting_QBoundingVolumeCall2)(const void *, int *);
class CuteQt3DRender_RayCasting_QBoundingVolume : public Qt3DRender::RayCasting::QBoundingVolume {
public:
  using Qt3DRender::RayCasting::QBoundingVolume::QBoundingVolume;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK10Qt3DRender10RayCasting15QBoundingVolume2idEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10Qt3DRender10RayCasting15QBoundingVolume10intersectsERKNS0_6QRay3DEP9QVector3DS6_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10Qt3DRender10RayCasting15QBoundingVolume4typeEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  Qt3DCore::QNodeId Qt3DRender::RayCasting::QBoundingVolume::id() const
  Qt3DCore::QNodeId id() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_RayCasting_QBoundingVolumeCall0 call = reinterpret_cast<CuteQt3DRender_RayCasting_QBoundingVolumeCall0>(taken[0]);
      const Qt3DCore::QNodeId * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  bool Qt3DRender::RayCasting::QBoundingVolume::intersects(const QRay3D
  //      &ray, Vector3D *q, Vector3D *uvw) const
  bool intersects(
      const Qt3DRender::RayCasting::QRay3D &ray,
      Vector3D *q,
      Vector3D *uvw) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_RayCasting_QBoundingVolumeCall1 call = reinterpret_cast<CuteQt3DRender_RayCasting_QBoundingVolumeCall1>(taken[1]);
      bool given = call(this, &ray, q, uvw, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  Type Qt3DRender::RayCasting::QBoundingVolume::type() const
  Qt3DRender::RayCasting::QBoundingVolume::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_RayCasting_QBoundingVolumeCall2 call = reinterpret_cast<CuteQt3DRender_RayCasting_QBoundingVolumeCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<Qt3DRender::RayCasting::QBoundingVolume::Type>(given);
    }
    return {};
  }
};

//  Qt3DRender::RayCasting::QBoundingVolume::QBoundingVolume()
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QBoundingVolume *ritual_ZN10Qt3DRender10RayCasting15QBoundingVolumeC1Ev() {
  return new CuteQt3DRender_RayCasting_QBoundingVolume();
}

//  Qt3DRender::RayCasting::QBoundingVolume::~QBoundingVolume()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting15QBoundingVolumeD1Ev(
    Qt3DRender::RayCasting::QBoundingVolume *self) {
  delete self;
}

//  Qt3DCore::QNodeId Qt3DRender::RayCasting::QBoundingVolume::id() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender10RayCasting15QBoundingVolume2idEv(
    const Qt3DRender::RayCasting::QBoundingVolume *self) {
  return new Qt3DCore::QNodeId(self->id());
}

//  bool Qt3DRender::RayCasting::QBoundingVolume::intersects(const QRay3D
//      &ray, Vector3D *q, Vector3D *uvw) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender10RayCasting15QBoundingVolume10intersectsERKNS0_6QRay3DEP9QVector3DS6_(
    const Qt3DRender::RayCasting::QBoundingVolume *self,
    const Qt3DRender::RayCasting::QRay3D *ray,
    Vector3D *q,
    Vector3D *uvw) {
  return self->intersects(*ray, q, uvw);
}

//  Type Qt3DRender::RayCasting::QBoundingVolume::type() const
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QBoundingVolume::Type ritual_ZNK10Qt3DRender10RayCasting15QBoundingVolume4typeEv(
    const Qt3DRender::RayCasting::QBoundingVolume *self) {
  return self->type();
}

//  a Python function taken by a CuteQt3DRender_RayCasting_QBoundingVolume,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_RayCasting_QBoundingVolume(
    Qt3DRender::RayCasting::QBoundingVolume *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_RayCasting_QBoundingVolume *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<Qt3DRender::RayCasting::QBoundingVolume *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::RayCasting::QBoundingVolume *> *ritual_list_make_Qt3DRender__RayCasting__QBoundingVolume_ptr() {
  return new QList<Qt3DRender::RayCasting::QBoundingVolume *>();
}

//  void QList<Qt3DRender::RayCasting::QBoundingVolume *>::append(const
//      Qt3DRender::RayCasting::QBoundingVolume * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__RayCasting__QBoundingVolume_ptr(
    QList<Qt3DRender::RayCasting::QBoundingVolume *> *self,
    Qt3DRender::RayCasting::QBoundingVolume *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DRender::RayCasting::QBoundingVolume *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__RayCasting__QBoundingVolume_ptr(
    const QList<Qt3DRender::RayCasting::QBoundingVolume *> *self) {
  return self->size();
}

//  const Qt3DRender::RayCasting::QBoundingVolume *
//      &QList<Qt3DRender::RayCasting::QBoundingVolume *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QBoundingVolume *ritual_list_at_Qt3DRender__RayCasting__QBoundingVolume_ptr(
    const QList<Qt3DRender::RayCasting::QBoundingVolume *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DRender::RayCasting::QBoundingVolume *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__RayCasting__QBoundingVolume_ptr(
    QList<Qt3DRender::RayCasting::QBoundingVolume *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::RayCasting::QBoundingVolume, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_RayCasting_QBoundingVolume() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::RayCasting::QBoundingVolume>());
}

//  the QMetaType of QList<Qt3DRender::RayCasting::QBoundingVolume *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__RayCasting__QBoundingVolume_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::RayCasting::QBoundingVolume *>>());
}

//  the QMetaSequence of QList<Qt3DRender::RayCasting::QBoundingVolume *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__RayCasting__QBoundingVolume_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::RayCasting::QBoundingVolume *>>());
}
