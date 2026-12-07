//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderinstancetable_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderinstancetable_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtGui/qmatrix4x4.h>
#include <QtGui/qvectornd.h>

//  QSSGRenderInstanceTable::QSSGRenderInstanceTable()
extern "C" Q_DECL_EXPORT
QSSGRenderInstanceTable *ritual_ZN23QSSGRenderInstanceTableC1Ev() {
  return new QSSGRenderInstanceTable();
}

//  int QSSGRenderInstanceTable::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QSSGRenderInstanceTable5countEv(
    const QSSGRenderInstanceTable *self) {
  return self->count();
}

//  qsizetype QSSGRenderInstanceTable::dataSize() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK23QSSGRenderInstanceTable8dataSizeEv(
    const QSSGRenderInstanceTable *self) {
  return self->dataSize();
}

//  const void *QSSGRenderInstanceTable::constData() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK23QSSGRenderInstanceTable9constDataEv(
    const QSSGRenderInstanceTable *self) {
  return self->constData();
}

//  void QSSGRenderInstanceTable::setData(const QByteArray &data, int count,
//      int stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGRenderInstanceTable7setDataERK10QByteArrayii(
    QSSGRenderInstanceTable *self,
    const QByteArray *data,
    int count,
    int stride) {
  self->setData(*data, count, stride);
}

//  void QSSGRenderInstanceTable::setInstanceCountOverride(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGRenderInstanceTable24setInstanceCountOverrideEi(
    QSSGRenderInstanceTable *self,
    int count) {
  self->setInstanceCountOverride(count);
}

//  int QSSGRenderInstanceTable::serial() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QSSGRenderInstanceTable6serialEv(
    const QSSGRenderInstanceTable *self) {
  return self->serial();
}

//  int QSSGRenderInstanceTable::stride() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QSSGRenderInstanceTable6strideEv(
    const QSSGRenderInstanceTable *self) {
  return self->stride();
}

//  bool QSSGRenderInstanceTable::hasTransparency()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QSSGRenderInstanceTable15hasTransparencyEv(
    QSSGRenderInstanceTable *self) {
  return self->hasTransparency();
}

//  void QSSGRenderInstanceTable::setHasTransparency(bool t)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGRenderInstanceTable18setHasTransparencyEb(
    QSSGRenderInstanceTable *self,
    bool t) {
  self->setHasTransparency(t);
}

//  void QSSGRenderInstanceTable::setDepthSorting(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGRenderInstanceTable15setDepthSortingEb(
    QSSGRenderInstanceTable *self,
    bool enable) {
  self->setDepthSorting(enable);
}

//  bool QSSGRenderInstanceTable::isDepthSortingEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QSSGRenderInstanceTable21isDepthSortingEnabledEv(
    QSSGRenderInstanceTable *self) {
  return self->isDepthSortingEnabled();
}

//  QMatrix4x4 QSSGRenderInstanceTable::getTransform(int index) const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK23QSSGRenderInstanceTable12getTransformEi(
    const QSSGRenderInstanceTable *self,
    int index) {
  return new QMatrix4x4(self->getTransform(index));
}

//  void QSSGRenderInstanceTable::setShadowBoundsMinimum(const QVector3D
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGRenderInstanceTable22setShadowBoundsMinimumERK9QVector3D(
    QSSGRenderInstanceTable *self,
    const QVector3D *value) {
  self->setShadowBoundsMinimum(*value);
}

//  void QSSGRenderInstanceTable::setShadowBoundsMaximum(const QVector3D
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGRenderInstanceTable22setShadowBoundsMaximumERK9QVector3D(
    QSSGRenderInstanceTable *self,
    const QVector3D *value) {
  self->setShadowBoundsMaximum(*value);
}

//  QVector3D QSSGRenderInstanceTable::getShadowBoundsMinimum() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK23QSSGRenderInstanceTable22getShadowBoundsMinimumEv(
    const QSSGRenderInstanceTable *self) {
  return new QVector3D(self->getShadowBoundsMinimum());
}

//  QVector3D QSSGRenderInstanceTable::getShadowBoundsMaximum() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK23QSSGRenderInstanceTable22getShadowBoundsMaximumEv(
    const QSSGRenderInstanceTable *self) {
  return new QVector3D(self->getShadowBoundsMaximum());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QSSGRenderInstanceTable::instanceCount
extern "C" Q_DECL_EXPORT
int ritual_get_23QSSGRenderInstanceTable13instanceCount(
    QSSGRenderInstanceTable *self) {
  return self->instanceCount;
}

//  writes the data member int QSSGRenderInstanceTable::instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderInstanceTable13instanceCount(
    QSSGRenderInstanceTable *self,
    int value) {
  self->instanceCount = value;
}

//  reads the data member int QSSGRenderInstanceTable::instanceSerial
extern "C" Q_DECL_EXPORT
int ritual_get_23QSSGRenderInstanceTable14instanceSerial(
    QSSGRenderInstanceTable *self) {
  return self->instanceSerial;
}

//  writes the data member int QSSGRenderInstanceTable::instanceSerial
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderInstanceTable14instanceSerial(
    QSSGRenderInstanceTable *self,
    int value) {
  self->instanceSerial = value;
}

//  reads the data member int QSSGRenderInstanceTable::instanceStride
extern "C" Q_DECL_EXPORT
int ritual_get_23QSSGRenderInstanceTable14instanceStride(
    QSSGRenderInstanceTable *self) {
  return self->instanceStride;
}

//  writes the data member int QSSGRenderInstanceTable::instanceStride
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderInstanceTable14instanceStride(
    QSSGRenderInstanceTable *self,
    int value) {
  self->instanceStride = value;
}

//  reads the data member bool QSSGRenderInstanceTable::transparency
extern "C" Q_DECL_EXPORT
bool ritual_get_23QSSGRenderInstanceTable12transparency(
    QSSGRenderInstanceTable *self) {
  return self->transparency;
}

//  writes the data member bool QSSGRenderInstanceTable::transparency
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderInstanceTable12transparency(
    QSSGRenderInstanceTable *self,
    bool value) {
  self->transparency = value;
}

//  reads the data member bool QSSGRenderInstanceTable::depthSorting
extern "C" Q_DECL_EXPORT
bool ritual_get_23QSSGRenderInstanceTable12depthSorting(
    QSSGRenderInstanceTable *self) {
  return self->depthSorting;
}

//  writes the data member bool QSSGRenderInstanceTable::depthSorting
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderInstanceTable12depthSorting(
    QSSGRenderInstanceTable *self,
    bool value) {
  self->depthSorting = value;
}

//  reads the data member QVector3D
//      QSSGRenderInstanceTable::shadowBoundsMinimum
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_23QSSGRenderInstanceTable19shadowBoundsMinimum(
    QSSGRenderInstanceTable *self) {
  return &self->shadowBoundsMinimum;
}

//  writes the data member QVector3D
//      QSSGRenderInstanceTable::shadowBoundsMinimum
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderInstanceTable19shadowBoundsMinimum(
    QSSGRenderInstanceTable *self,
    const QVector3D *value) {
  self->shadowBoundsMinimum = *value;
}

//  reads the data member QVector3D
//      QSSGRenderInstanceTable::shadowBoundsMaximum
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_23QSSGRenderInstanceTable19shadowBoundsMaximum(
    QSSGRenderInstanceTable *self) {
  return &self->shadowBoundsMaximum;
}

//  writes the data member QVector3D
//      QSSGRenderInstanceTable::shadowBoundsMaximum
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderInstanceTable19shadowBoundsMaximum(
    QSSGRenderInstanceTable *self,
    const QVector3D *value) {
  self->shadowBoundsMaximum = *value;
}

//  reads the data member QByteArray QSSGRenderInstanceTable::table
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QSSGRenderInstanceTable5table(
    QSSGRenderInstanceTable *self) {
  return &self->table;
}

//  writes the data member QByteArray QSSGRenderInstanceTable::table
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderInstanceTable5table(
    QSSGRenderInstanceTable *self,
    const QByteArray *value) {
  self->table = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderInstanceTable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderInstanceTable() {
  return new QMetaType(QMetaType::fromType<QSSGRenderInstanceTable>());
}
