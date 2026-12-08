//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickwander_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickwander_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  WanderData::~WanderData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10WanderDataD1Ev(WanderData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  WanderData::WanderData()
extern "C" Q_DECL_EXPORT
WanderData *ritual_ZN10WanderDataC1Ev() {
  return new WanderData();
}

//  WanderData::WanderData(const WanderData &other)
extern "C" Q_DECL_EXPORT
WanderData *ritual_ZN10WanderDataC1ERKS_(const WanderData *other) {
  return new WanderData(*other);
}

//  reads the data member qreal WanderData::x_vel
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData5x_vel(WanderData *self) {
  return self->x_vel;
}

//  writes the data member qreal WanderData::x_vel
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData5x_vel(WanderData *self, qreal value) {
  self->x_vel = value;
}

//  reads the data member qreal WanderData::y_vel
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData5y_vel(WanderData *self) {
  return self->y_vel;
}

//  writes the data member qreal WanderData::y_vel
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData5y_vel(WanderData *self, qreal value) {
  self->y_vel = value;
}

//  reads the data member qreal WanderData::x_peak
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData6x_peak(WanderData *self) {
  return self->x_peak;
}

//  writes the data member qreal WanderData::x_peak
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData6x_peak(WanderData *self, qreal value) {
  self->x_peak = value;
}

//  reads the data member qreal WanderData::x_var
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData5x_var(WanderData *self) {
  return self->x_var;
}

//  writes the data member qreal WanderData::x_var
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData5x_var(WanderData *self, qreal value) {
  self->x_var = value;
}

//  reads the data member qreal WanderData::y_peak
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData6y_peak(WanderData *self) {
  return self->y_peak;
}

//  writes the data member qreal WanderData::y_peak
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData6y_peak(WanderData *self, qreal value) {
  self->y_peak = value;
}

//  reads the data member qreal WanderData::y_var
extern "C" Q_DECL_EXPORT
qreal ritual_get_10WanderData5y_var(WanderData *self) {
  return self->y_var;
}

//  writes the data member qreal WanderData::y_var
extern "C" Q_DECL_EXPORT
void ritual_set_10WanderData5y_var(WanderData *self, qreal value) {
  self->y_var = value;
}

//  Added by hand on 2026-11-30: the rituals of QHash<int, WanderData *>,
//  which the cute class calls; written as the generator writes those of
//  other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, WanderData *>: QHash<int, WanderData *>()
extern "C" Q_DECL_EXPORT
QHash<int, WanderData *> *ritual_map_make_QHash_int_WanderData_ptr() {
  return new QHash<int, WanderData *>();
}

//  QHash<int, WanderData *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_WanderData_ptr(
    QHash<int, WanderData *> *self,
    int key,
    WanderData *value) {
  self->insert(key, value);
}

//  QHash<int, WanderData *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_WanderData_ptr(
    const QHash<int, WanderData *> *self) {
  return self->size();
}

//  QHash<int, WanderData *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_WanderData_ptr(
    const QHash<int, WanderData *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, WanderData *>: the value at a place
extern "C" Q_DECL_EXPORT
WanderData *ritual_map_value_QHash_int_WanderData_ptr(
    const QHash<int, WanderData *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<int, WanderData *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_WanderData_ptr(
    const QHash<int, WanderData *> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, WanderData *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
WanderData *ritual_map_get_QHash_int_WanderData_ptr(
    const QHash<int, WanderData *> *self,
    int key) {
  return self->value(key);
}

//  QHash<int, WanderData *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_WanderData_ptr(QHash<int, WanderData *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of WanderData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_WanderData() {
  return new QMetaType(QMetaType::fromType<WanderData>());
}

//  the QMetaType of QHash<int, WanderData *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_WanderData_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<int, WanderData *>>());
}

//  the QMetaAssociation of QHash<int, WanderData *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_WanderData_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, WanderData *>>());
}
