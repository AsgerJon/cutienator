//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dgeometry_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dgeometry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DGeometryPrivate::Subset::~Subset()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuick3DGeometryPrivate6SubsetD1Ev(
    QQuick3DGeometryPrivate::Subset *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>

//  QQuick3DGeometryPrivate::Subset::Subset()
extern "C" Q_DECL_EXPORT
QQuick3DGeometryPrivate::Subset *ritual_ZN23QQuick3DGeometryPrivate6SubsetC1Ev() {
  return new QQuick3DGeometryPrivate::Subset();
}

//  QQuick3DGeometryPrivate::Subset::Subset(const
//      QQuick3DGeometryPrivate::Subset &other)
extern "C" Q_DECL_EXPORT
QQuick3DGeometryPrivate::Subset *ritual_ZN23QQuick3DGeometryPrivate6SubsetC1ERKS0_(
    const QQuick3DGeometryPrivate::Subset *other) {
  return new QQuick3DGeometryPrivate::Subset(*other);
}

//  reads the data member QString QQuick3DGeometryPrivate::Subset::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QQuick3DGeometryPrivate6Subset4name(
    QQuick3DGeometryPrivate::Subset *self) {
  return new QString(self->name);
}

//  writes the data member QString QQuick3DGeometryPrivate::Subset::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate6Subset4name(
    QQuick3DGeometryPrivate::Subset *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QVector3D
//      QQuick3DGeometryPrivate::Subset::boundsMin
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_23QQuick3DGeometryPrivate6Subset9boundsMin(
    QQuick3DGeometryPrivate::Subset *self) {
  return &self->boundsMin;
}

//  writes the data member QVector3D
//      QQuick3DGeometryPrivate::Subset::boundsMin
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate6Subset9boundsMin(
    QQuick3DGeometryPrivate::Subset *self,
    const QVector3D *value) {
  self->boundsMin = *value;
}

//  reads the data member QVector3D
//      QQuick3DGeometryPrivate::Subset::boundsMax
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_23QQuick3DGeometryPrivate6Subset9boundsMax(
    QQuick3DGeometryPrivate::Subset *self) {
  return &self->boundsMax;
}

//  writes the data member QVector3D
//      QQuick3DGeometryPrivate::Subset::boundsMax
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate6Subset9boundsMax(
    QQuick3DGeometryPrivate::Subset *self,
    const QVector3D *value) {
  self->boundsMax = *value;
}

//  reads the data member quint32 QQuick3DGeometryPrivate::Subset::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_23QQuick3DGeometryPrivate6Subset6offset(
    QQuick3DGeometryPrivate::Subset *self) {
  return self->offset;
}

//  writes the data member quint32 QQuick3DGeometryPrivate::Subset::offset
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate6Subset6offset(
    QQuick3DGeometryPrivate::Subset *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member quint32 QQuick3DGeometryPrivate::Subset::count
extern "C" Q_DECL_EXPORT
quint32 ritual_get_23QQuick3DGeometryPrivate6Subset5count(
    QQuick3DGeometryPrivate::Subset *self) {
  return self->count;
}

//  writes the data member quint32 QQuick3DGeometryPrivate::Subset::count
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuick3DGeometryPrivate6Subset5count(
    QQuick3DGeometryPrivate::Subset *self,
    quint32 value) {
  self->count = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QQuick3DGeometryPrivate::Subset>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DGeometryPrivate::Subset> *ritual_list_make_QQuick3DGeometryPrivate__Subset() {
  return new QList<QQuick3DGeometryPrivate::Subset>();
}

//  void QList<QQuick3DGeometryPrivate::Subset>::append(const
//      QQuick3DGeometryPrivate::Subset &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DGeometryPrivate__Subset(
    QList<QQuick3DGeometryPrivate::Subset> *self,
    const QQuick3DGeometryPrivate::Subset *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DGeometryPrivate::Subset>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DGeometryPrivate__Subset(
    const QList<QQuick3DGeometryPrivate::Subset> *self) {
  return self->size();
}

//  const QQuick3DGeometryPrivate::Subset
//      &QList<QQuick3DGeometryPrivate::Subset>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DGeometryPrivate::Subset *ritual_list_at_QQuick3DGeometryPrivate__Subset(
    const QList<QQuick3DGeometryPrivate::Subset> *self,
    long long index) {
  return new QQuick3DGeometryPrivate::Subset(self->at(index));
}

//  QList<QQuick3DGeometryPrivate::Subset>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DGeometryPrivate__Subset(
    QList<QQuick3DGeometryPrivate::Subset> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DGeometryPrivate::Subset, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DGeometryPrivate_Subset() {
  return new QMetaType(QMetaType::fromType<QQuick3DGeometryPrivate::Subset>());
}

//  the QMetaType of QList<QQuick3DGeometryPrivate::Subset>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DGeometryPrivate__Subset() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DGeometryPrivate::Subset>>());
}

//  the QMetaSequence of QList<QQuick3DGeometryPrivate::Subset>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DGeometryPrivate__Subset() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DGeometryPrivate::Subset>>());
}
