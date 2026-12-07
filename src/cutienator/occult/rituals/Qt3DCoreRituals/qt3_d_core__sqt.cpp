//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/sqt_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/sqt_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>

//  Qt3DCore::Sqt::Sqt()
extern "C" Q_DECL_EXPORT
Qt3DCore::Sqt *ritual_ZN8Qt3DCore3SqtC1Ev() {
  return new Qt3DCore::Sqt();
}

//  QMatrix4x4 Qt3DCore::Sqt::toMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK8Qt3DCore3Sqt8toMatrixEv(const Qt3DCore::Sqt *self) {
  return new QMatrix4x4(self->toMatrix());
}

//  bool Qt3DCore::Sqt::operator==(const Sqt &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore3SqteqERKS0_(
    const Qt3DCore::Sqt *self,
    const Qt3DCore::Sqt *rhs) {
  return self->operator==(*rhs);
}

//  Qt3DCore::Sqt::~Sqt()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore3SqtD1Ev(Qt3DCore::Sqt *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qquaternion.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  Qt3DCore::Sqt::Sqt(const Qt3DCore::Sqt &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::Sqt *ritual_ZN8Qt3DCore3SqtC1ERKS0_(const Qt3DCore::Sqt *other) {
  return new Qt3DCore::Sqt(*other);
}

//  reads the data member QQuaternion Qt3DCore::Sqt::rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_8Qt3DCore3Sqt8rotation(Qt3DCore::Sqt *self) {
  return &self->rotation;
}

//  writes the data member QQuaternion Qt3DCore::Sqt::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore3Sqt8rotation(
    Qt3DCore::Sqt *self,
    const QQuaternion *value) {
  self->rotation = *value;
}

//  reads the data member QVector3D Qt3DCore::Sqt::scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore3Sqt5scale(Qt3DCore::Sqt *self) {
  return &self->scale;
}

//  writes the data member QVector3D Qt3DCore::Sqt::scale
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore3Sqt5scale(
    Qt3DCore::Sqt *self,
    const QVector3D *value) {
  self->scale = *value;
}

//  reads the data member float Qt3DCore::Sqt::pad1
extern "C" Q_DECL_EXPORT
float ritual_get_8Qt3DCore3Sqt4pad1(Qt3DCore::Sqt *self) {
  return self->pad1;
}

//  writes the data member float Qt3DCore::Sqt::pad1
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore3Sqt4pad1(Qt3DCore::Sqt *self, float value) {
  self->pad1 = value;
}

//  reads the data member QVector3D Qt3DCore::Sqt::translation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_8Qt3DCore3Sqt11translation(Qt3DCore::Sqt *self) {
  return &self->translation;
}

//  writes the data member QVector3D Qt3DCore::Sqt::translation
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore3Sqt11translation(
    Qt3DCore::Sqt *self,
    const QVector3D *value) {
  self->translation = *value;
}

//  reads the data member float Qt3DCore::Sqt::pad2
extern "C" Q_DECL_EXPORT
float ritual_get_8Qt3DCore3Sqt4pad2(Qt3DCore::Sqt *self) {
  return self->pad2;
}

//  writes the data member float Qt3DCore::Sqt::pad2
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore3Sqt4pad2(Qt3DCore::Sqt *self, float value) {
  self->pad2 = value;
}

//  QList<Qt3DCore::Sqt>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::Sqt> *ritual_list_make_Qt3DCore__Sqt() {
  return new QList<Qt3DCore::Sqt>();
}

//  void QList<Qt3DCore::Sqt>::append(const Qt3DCore::Sqt &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DCore__Sqt(
    QList<Qt3DCore::Sqt> *self,
    const Qt3DCore::Sqt *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DCore::Sqt>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DCore__Sqt(const QList<Qt3DCore::Sqt> *self) {
  return self->size();
}

//  const Qt3DCore::Sqt &QList<Qt3DCore::Sqt>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DCore::Sqt *ritual_list_at_Qt3DCore__Sqt(
    const QList<Qt3DCore::Sqt> *self,
    long long index) {
  return new Qt3DCore::Sqt(self->at(index));
}

//  QList<Qt3DCore::Sqt>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DCore__Sqt(QList<Qt3DCore::Sqt> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::Sqt, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_Sqt() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::Sqt>());
}

//  the QMetaType of QList<Qt3DCore::Sqt>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DCore__Sqt() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DCore::Sqt>>());
}

//  the QMetaSequence of QList<Qt3DCore::Sqt>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DCore__Sqt() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DCore::Sqt>>());
}
