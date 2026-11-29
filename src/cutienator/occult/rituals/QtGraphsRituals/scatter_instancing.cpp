//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/scatterinstancing_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/scatterinstancing_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  const QMetaObject *ScatterInstancing::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17ScatterInstancing10metaObjectEv(
    const ScatterInstancing *self) {
  return self->metaObject();
}

//  void *ScatterInstancing::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17ScatterInstancing11qt_metacastEPKc(
    ScatterInstancing *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int ScatterInstancing::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17ScatterInstancing11qt_metacallEN11QMetaObject4CallEiPPv(
    ScatterInstancing *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString ScatterInstancing::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17ScatterInstancing2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(ScatterInstancing::tr(s, c, n));
}

//  ScatterInstancing::ScatterInstancing()
extern "C" Q_DECL_EXPORT
ScatterInstancing *ritual_ZN17ScatterInstancingC1Ev() {
  return new ScatterInstancing();
}

//  const QList<DataItemHolder> &ScatterInstancing::dataArray() const
extern "C" Q_DECL_EXPORT
QList<DataItemHolder> *ritual_ZNK17ScatterInstancing9dataArrayEv(
    const ScatterInstancing *self) {
  return new QList<DataItemHolder>(self->dataArray());
}

//  void ScatterInstancing::setDataArray(const QList<DataItemHolder>
//      &newDataArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterInstancing12setDataArrayERK5QListI14DataItemHolderE(
    ScatterInstancing *self,
    const QList<DataItemHolder> *newDataArray) {
  self->setDataArray(*newDataArray);
}

//  void ScatterInstancing::hideDataItem(qsizetype index)
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterInstancing12hideDataItemEx(
    ScatterInstancing *self,
    qsizetype index) {
  self->hideDataItem(index);
}

//  void ScatterInstancing::unhidePreviousDataItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterInstancing22unhidePreviousDataItemEv(
    ScatterInstancing *self) {
  self->unhidePreviousDataItem();
}

//  void ScatterInstancing::resetVisibilty()
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterInstancing14resetVisibiltyEv(
    ScatterInstancing *self) {
  self->resetVisibilty();
}

//  const QList<float> &ScatterInstancing::customData() const
extern "C" Q_DECL_EXPORT
const QList<float> *ritual_ZNK17ScatterInstancing10customDataEv(
    const ScatterInstancing *self) {
  return &(self->customData());
}

//  void ScatterInstancing::setCustomData(const QList<float> &newCustomData)
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterInstancing13setCustomDataERK5QListIfE(
    ScatterInstancing *self,
    const QList<float> *newCustomData) {
  self->setCustomData(*newCustomData);
}

//  void ScatterInstancing::markDataDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterInstancing13markDataDirtyEv(ScatterInstancing *self) {
  self->markDataDirty();
}

//  bool ScatterInstancing::rangeGradient() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17ScatterInstancing13rangeGradientEv(
    const ScatterInstancing *self) {
  return self->rangeGradient();
}

//  void ScatterInstancing::setRangeGradient(bool newRangeGradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterInstancing16setRangeGradientEb(
    ScatterInstancing *self,
    bool newRangeGradient) {
  self->setRangeGradient(newRangeGradient);
}

//  void ScatterInstancing::setTransparency(bool transparency)
extern "C" Q_DECL_EXPORT
void ritual_ZN17ScatterInstancing15setTransparencyEb(
    ScatterInstancing *self,
    bool transparency) {
  self->setTransparency(transparency);
}

//  bool ScatterInstancing::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17ScatterInstancing7isDirtyEv(const ScatterInstancing *self) {
  return self->isDirty();
}

//  QByteArray ScatterInstancing::getInstanceBuffer(int *instanceCount)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN17ScatterInstancing17getInstanceBufferEPi(
    ScatterInstancing *self,
    int *instanceCount) {
  return new QByteArray(self->getInstanceBuffer(instanceCount));
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  reads the data member QByteArray ScatterInstancing::m_instanceData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17ScatterInstancing14m_instanceData(
    ScatterInstancing *self) {
  return &self->m_instanceData;
}

//  writes the data member QByteArray ScatterInstancing::m_instanceData
extern "C" Q_DECL_EXPORT
void ritual_set_17ScatterInstancing14m_instanceData(
    ScatterInstancing *self,
    const QByteArray *value) {
  self->m_instanceData = *value;
}

//  reads the data member QList<DataItemHolder>
//      ScatterInstancing::m_dataArray
extern "C" Q_DECL_EXPORT
QList<DataItemHolder> *ritual_get_17ScatterInstancing11m_dataArray(
    ScatterInstancing *self) {
  return &self->m_dataArray;
}

//  writes the data member QList<DataItemHolder>
//      ScatterInstancing::m_dataArray
extern "C" Q_DECL_EXPORT
void ritual_set_17ScatterInstancing11m_dataArray(
    ScatterInstancing *self,
    const QList<DataItemHolder> *value) {
  self->m_dataArray = *value;
}

//  reads the data member QList<float> ScatterInstancing::m_customData
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_17ScatterInstancing12m_customData(
    ScatterInstancing *self) {
  return &self->m_customData;
}

//  writes the data member QList<float> ScatterInstancing::m_customData
extern "C" Q_DECL_EXPORT
void ritual_set_17ScatterInstancing12m_customData(
    ScatterInstancing *self,
    const QList<float> *value) {
  self->m_customData = *value;
}

//  reads the data member int ScatterInstancing::m_instanceCount
extern "C" Q_DECL_EXPORT
int ritual_get_17ScatterInstancing15m_instanceCount(
    ScatterInstancing *self) {
  return self->m_instanceCount;
}

//  writes the data member int ScatterInstancing::m_instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_17ScatterInstancing15m_instanceCount(
    ScatterInstancing *self,
    int value) {
  self->m_instanceCount = value;
}

//  reads the data member bool ScatterInstancing::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_17ScatterInstancing7m_dirty(ScatterInstancing *self) {
  return self->m_dirty;
}

//  writes the data member bool ScatterInstancing::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_17ScatterInstancing7m_dirty(
    ScatterInstancing *self,
    bool value) {
  self->m_dirty = value;
}

//  reads the data member bool ScatterInstancing::m_rangeGradient
extern "C" Q_DECL_EXPORT
bool ritual_get_17ScatterInstancing15m_rangeGradient(
    ScatterInstancing *self) {
  return self->m_rangeGradient;
}

//  writes the data member bool ScatterInstancing::m_rangeGradient
extern "C" Q_DECL_EXPORT
void ritual_set_17ScatterInstancing15m_rangeGradient(
    ScatterInstancing *self,
    bool value) {
  self->m_rangeGradient = value;
}

//  reads the data member qsizetype ScatterInstancing::m_previousHideIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17ScatterInstancing19m_previousHideIndex(
    ScatterInstancing *self) {
  return self->m_previousHideIndex;
}

//  writes the data member qsizetype ScatterInstancing::m_previousHideIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17ScatterInstancing19m_previousHideIndex(
    ScatterInstancing *self,
    qsizetype value) {
  self->m_previousHideIndex = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
