//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCCachedPath::~QCCachedPath()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCCachedPathD1Ev(QCCachedPath *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCCachedPath::QCCachedPath()
extern "C" Q_DECL_EXPORT
QCCachedPath *ritual_ZN12QCCachedPathC1Ev() {
  return new QCCachedPath();
}

//  QCCachedPath::QCCachedPath(const QCCachedPath &other)
extern "C" Q_DECL_EXPORT
QCCachedPath *ritual_ZN12QCCachedPathC1ERKS_(const QCCachedPath *other) {
  return new QCCachedPath(*other);
}

//  reads the data member int QCCachedPath::pathGroup
extern "C" Q_DECL_EXPORT
int ritual_get_12QCCachedPath9pathGroup(QCCachedPath *self) {
  return self->pathGroup;
}

//  writes the data member int QCCachedPath::pathGroup
extern "C" Q_DECL_EXPORT
void ritual_set_12QCCachedPath9pathGroup(QCCachedPath *self, int value) {
  self->pathGroup = value;
}

//  reads the data member int QCCachedPath::pathIterations
extern "C" Q_DECL_EXPORT
int ritual_get_12QCCachedPath14pathIterations(QCCachedPath *self) {
  return self->pathIterations;
}

//  writes the data member int QCCachedPath::pathIterations
extern "C" Q_DECL_EXPORT
void ritual_set_12QCCachedPath14pathIterations(
    QCCachedPath *self,
    int value) {
  self->pathIterations = value;
}

//  reads the data member int QCCachedPath::commandsCount
extern "C" Q_DECL_EXPORT
int ritual_get_12QCCachedPath13commandsCount(QCCachedPath *self) {
  return self->commandsCount;
}

//  writes the data member int QCCachedPath::commandsCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QCCachedPath13commandsCount(
    QCCachedPath *self,
    int value) {
  self->commandsCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<uint, QCCachedPath>: QHash<uint, QCCachedPath>()
extern "C" Q_DECL_EXPORT
QHash<uint, QCCachedPath> *ritual_map_make_QHash_quint32_QCCachedPath() {
  return new QHash<uint, QCCachedPath>();
}

//  QHash<uint, QCCachedPath>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_quint32_QCCachedPath(
    QHash<uint, QCCachedPath> *self,
    uint key,
    const QCCachedPath *value) {
  self->insert(key, *value);
}

//  QHash<uint, QCCachedPath>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_quint32_QCCachedPath(
    const QHash<uint, QCCachedPath> *self) {
  return self->size();
}

//  QHash<uint, QCCachedPath>: the key at a place
extern "C" Q_DECL_EXPORT
uint ritual_map_key_QHash_quint32_QCCachedPath(
    const QHash<uint, QCCachedPath> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<uint, QCCachedPath>: the value at a place
extern "C" Q_DECL_EXPORT
QCCachedPath *ritual_map_value_QHash_quint32_QCCachedPath(
    const QHash<uint, QCCachedPath> *self,
    long long index) {
  return new QCCachedPath(*std::next(self->constBegin(), index));
}

//  QHash<uint, QCCachedPath>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_quint32_QCCachedPath(
    const QHash<uint, QCCachedPath> *self,
    uint key) {
  return self->contains(key);
}

//  QHash<uint, QCCachedPath>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QCCachedPath *ritual_map_get_QHash_quint32_QCCachedPath(
    const QHash<uint, QCCachedPath> *self,
    uint key) {
  return new QCCachedPath(self->value(key));
}

//  QHash<uint, QCCachedPath>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_quint32_QCCachedPath(
    QHash<uint, QCCachedPath> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCCachedPath, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCCachedPath() {
  return new QMetaType(QMetaType::fromType<QCCachedPath>());
}

//  the QMetaType of QHash<uint, QCCachedPath>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_quint32_QCCachedPath() {
  return new QMetaType(QMetaType::fromType<QHash<uint, QCCachedPath>>());
}

//  the QMetaAssociation of QHash<uint, QCCachedPath>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_quint32_QCCachedPath() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<uint, QCCachedPath>>());
}
