//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgdefaultglyphnode_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgdefaultglyphnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  QSGDefaultGlyphNode::GlyphInfo::GlyphInfo()
extern "C" Q_DECL_EXPORT
QSGDefaultGlyphNode::GlyphInfo *ritual_ZN19QSGDefaultGlyphNode9GlyphInfoC1Ev() {
  return new QSGDefaultGlyphNode::GlyphInfo();
}

//  reads the data member QList<quint32>
//      QSGDefaultGlyphNode::GlyphInfo::indexes
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_19QSGDefaultGlyphNode9GlyphInfo7indexes(
    QSGDefaultGlyphNode::GlyphInfo *self) {
  return &self->indexes;
}

//  writes the data member QList<quint32>
//      QSGDefaultGlyphNode::GlyphInfo::indexes
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGDefaultGlyphNode9GlyphInfo7indexes(
    QSGDefaultGlyphNode::GlyphInfo *self,
    const QList<unsigned int> *value) {
  self->indexes = *value;
}

//  reads the data member QList<QPointF>
//      QSGDefaultGlyphNode::GlyphInfo::positions
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_get_19QSGDefaultGlyphNode9GlyphInfo9positions(
    QSGDefaultGlyphNode::GlyphInfo *self) {
  return &self->positions;
}

//  writes the data member QList<QPointF>
//      QSGDefaultGlyphNode::GlyphInfo::positions
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGDefaultGlyphNode9GlyphInfo9positions(
    QSGDefaultGlyphNode::GlyphInfo *self,
    const QList<QPointF> *value) {
  self->positions = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGDefaultGlyphNode::GlyphInfo::~GlyphInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSGDefaultGlyphNode9GlyphInfoD1Ev(
    QSGDefaultGlyphNode::GlyphInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGDefaultGlyphNode::GlyphInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDefaultGlyphNode_GlyphInfo() {
  return new QMetaType(QMetaType::fromType<QSGDefaultGlyphNode::GlyphInfo>());
}
