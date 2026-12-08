//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/barinstancing_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/barinstancing_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  BarItemHolder::~BarItemHolder()
extern "C" Q_DECL_EXPORT
void ritual_ZN13BarItemHolderD1Ev(BarItemHolder *self) {
  delete self;
}

//  QList<BarItemHolder *>::QList()
extern "C" Q_DECL_EXPORT
QList<BarItemHolder *> *ritual_list_make_BarItemHolder_ptr() {
  return new QList<BarItemHolder *>();
}

//  void QList<BarItemHolder *>::append(const BarItemHolder * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_BarItemHolder_ptr(
    QList<BarItemHolder *> *self,
    BarItemHolder *element) {
  self->append(element);
}

//  qsizetype QList<BarItemHolder *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_BarItemHolder_ptr(
    const QList<BarItemHolder *> *self) {
  return self->size();
}

//  const BarItemHolder * &QList<BarItemHolder *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
BarItemHolder *ritual_list_at_BarItemHolder_ptr(
    const QList<BarItemHolder *> *self,
    long long index) {
  return self->at(index);
}

//  QList<BarItemHolder *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_BarItemHolder_ptr(QList<BarItemHolder *> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qpoint.h>
#include <QtGui/qcolor.h>

//  BarItemHolder::BarItemHolder()
extern "C" Q_DECL_EXPORT
BarItemHolder *ritual_ZN13BarItemHolderC1Ev() {
  return new BarItemHolder();
}

//  BarItemHolder::BarItemHolder(const BarItemHolder &other)
extern "C" Q_DECL_EXPORT
BarItemHolder *ritual_ZN13BarItemHolderC1ERKS_(const BarItemHolder *other) {
  return new BarItemHolder(*other);
}

//  reads the data member QVector3D BarItemHolder::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13BarItemHolder8position(BarItemHolder *self) {
  return &self->position;
}

//  writes the data member QVector3D BarItemHolder::position
extern "C" Q_DECL_EXPORT
void ritual_set_13BarItemHolder8position(
    BarItemHolder *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QQuaternion BarItemHolder::rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_13BarItemHolder8rotation(BarItemHolder *self) {
  return &self->rotation;
}

//  writes the data member QQuaternion BarItemHolder::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_13BarItemHolder8rotation(
    BarItemHolder *self,
    const QQuaternion *value) {
  self->rotation = *value;
}

//  reads the data member QVector3D BarItemHolder::scale
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13BarItemHolder5scale(BarItemHolder *self) {
  return &self->scale;
}

//  writes the data member QVector3D BarItemHolder::scale
extern "C" Q_DECL_EXPORT
void ritual_set_13BarItemHolder5scale(
    BarItemHolder *self,
    const QVector3D *value) {
  self->scale = *value;
}

//  reads the data member QPoint BarItemHolder::coord
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_13BarItemHolder5coord(BarItemHolder *self) {
  return &self->coord;
}

//  writes the data member QPoint BarItemHolder::coord
extern "C" Q_DECL_EXPORT
void ritual_set_13BarItemHolder5coord(
    BarItemHolder *self,
    const QPoint *value) {
  self->coord = *value;
}

//  reads the data member float BarItemHolder::heightValue
extern "C" Q_DECL_EXPORT
float ritual_get_13BarItemHolder11heightValue(BarItemHolder *self) {
  return self->heightValue;
}

//  writes the data member float BarItemHolder::heightValue
extern "C" Q_DECL_EXPORT
void ritual_set_13BarItemHolder11heightValue(
    BarItemHolder *self,
    float value) {
  self->heightValue = value;
}

//  reads the data member bool BarItemHolder::selectedBar
extern "C" Q_DECL_EXPORT
bool ritual_get_13BarItemHolder11selectedBar(BarItemHolder *self) {
  return self->selectedBar;
}

//  writes the data member bool BarItemHolder::selectedBar
extern "C" Q_DECL_EXPORT
void ritual_set_13BarItemHolder11selectedBar(
    BarItemHolder *self,
    bool value) {
  self->selectedBar = value;
}

//  reads the data member QColor BarItemHolder::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_13BarItemHolder5color(BarItemHolder *self) {
  return &self->color;
}

//  writes the data member QColor BarItemHolder::color
extern "C" Q_DECL_EXPORT
void ritual_set_13BarItemHolder5color(
    BarItemHolder *self,
    const QColor *value) {
  self->color = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  the QMetaType of BarItemHolder, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_BarItemHolder() {
  return new QMetaType(QMetaType::fromType<BarItemHolder>());
}

//  the QMetaType of QList<BarItemHolder *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_BarItemHolder_ptr() {
  return new QMetaType(QMetaType::fromType<QList<BarItemHolder *>>());
}

//  the QMetaSequence of QList<BarItemHolder *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_BarItemHolder_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<BarItemHolder *>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
