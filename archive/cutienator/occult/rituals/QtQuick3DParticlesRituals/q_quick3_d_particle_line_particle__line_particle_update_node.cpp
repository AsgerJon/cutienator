//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h>
#include <QtQuick3DParticles/private/qquick3dparticlesystem_p.h>
#include <QtQuick3DParticles/private/qquick3dparticlerandomizer_p.h>
#include <QtQuick3DParticles/private/qquick3dparticleutils_p.h>
#include <QtQuick3D/private/qquick3dobject_p.h>
#include <algorithm>
#include <QtQuick3DParticles/private/qquick3dparticlespriteparticle_p.h>
#include <QtQuick3DParticles/private/qquick3dparticleemitter_p.h>
#include <QtQuick3D/private/qquick3dobject_p.h>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/quick3dparticles/qquick3dparticlelineparticle.cpp, line 303, as _ZN28QQuick3DParticleLineParticle22LineParticleUpdateNode17updateSpatialNodeEP21QSSGRenderGraphObject
inline QSSGRenderGraphObject *QQuick3DParticleLineParticle::LineParticleUpdateNode::updateSpatialNode(QSSGRenderGraphObject *node)
{
    if (m_particle) {
        QQuick3DParticleLineParticle *lineParticle = qobject_cast<QQuick3DParticleLineParticle *>(m_particle);
        node = lineParticle->updateParticleNode(this, node);
        lineParticle->updateLineNode(node);
        QQuick3DNode::updateSpatialNode(node);
        Q_QUICK3D_PROFILE_ASSIGN_ID_SG(lineParticle, node);
        auto particles = static_cast<QSSGRenderParticles *>(node);

        lineParticle->updateLineBuffer(this, particles);

        m_nodeDirty = false;
    }
    return node;
}

//  from ../qtquick3d/src/quick3dparticles/qquick3dparticlespriteparticle.cpp, line 354, as _ZN30QQuick3DParticleSpriteParticle18ParticleUpdateNode17updateSpatialNodeEP21QSSGRenderGraphObject
inline QSSGRenderGraphObject *QQuick3DParticleSpriteParticle::ParticleUpdateNode::updateSpatialNode(QSSGRenderGraphObject *node)
{
    if (m_particle) {
        node = m_particle->updateParticleNode(this, node);
        QQuick3DNode::updateSpatialNode(node);
        Q_QUICK3D_PROFILE_ASSIGN_ID_SG(m_particle, node);
        auto particles = static_cast<QSSGRenderParticles *>(node);

        if (m_particle->m_featureLevel == QQuick3DParticleSpriteParticle::Animated || m_particle->m_featureLevel == QQuick3DParticleSpriteParticle::AnimatedVLight)
            m_particle->updateAnimatedParticleBuffer(this, particles);
        else
            m_particle->updateParticleBuffer(this, particles);

        m_nodeDirty = false;
    }
    return node;
}
//  -----------------------------------------------------------------------

//  A QQuick3DParticleLineParticle::LineParticleUpdateNode that Python can take functions over in. Every QQuick3DParticleLineParticle::LineParticleUpdateNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuick3DParticleLineParticle_LineParticleUpdateNodeCall0)(const void *, QSSGRenderGraphObject *, int *);
class CuteQQuick3DParticleLineParticle_LineParticleUpdateNode : public QQuick3DParticleLineParticle::LineParticleUpdateNode {
public:
  using QQuick3DParticleLineParticle::LineParticleUpdateNode::LineParticleUpdateNode;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN28QQuick3DParticleLineParticle22LineParticleUpdateNode17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QSSGRenderGraphObject *QQuick3DParticleLineParticle::LineParticleUpda
  //      teNode::updateSpatialNode(QSSGRenderGraphObject *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DParticleLineParticle_LineParticleUpdateNodeCall0 call = reinterpret_cast<CuteQQuick3DParticleLineParticle_LineParticleUpdateNodeCall0>(taken[0]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DParticleLineParticle::LineParticleUpdateNode::updateSpatialNode(node);
  }
};

//  QQuick3DParticleLineParticle::LineParticleUpdateNode::LineParticleUpdateN
//      ode(QQuick3DNode *parent)
extern "C" Q_DECL_EXPORT
QQuick3DParticleLineParticle::LineParticleUpdateNode *ritual_ZN28QQuick3DParticleLineParticle22LineParticleUpdateNodeC1EP12QQuick3DNode(
    QQuick3DNode *parent) {
  return new CuteQQuick3DParticleLineParticle_LineParticleUpdateNode(parent);
}

//  QSSGRenderGraphObject *QQuick3DParticleLineParticle::LineParticleUpdateNo
//      de::updateSpatialNode(QSSGRenderGraphObject *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_ZN28QQuick3DParticleLineParticle22LineParticleUpdateNode17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DParticleLineParticle::LineParticleUpdateNode *self,
    QSSGRenderGraphObject *node) {
  return self->updateSpatialNode(node);
}

//  a Python function taken by a
//      CuteQQuick3DParticleLineParticle_LineParticleUpdateNode, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DParticleLineParticle_LineParticleUpdateNode(
    QQuick3DParticleLineParticle::LineParticleUpdateNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DParticleLineParticle_LineParticleUpdateNode *>(self)->take(key, call);
}

//  QSSGRenderGraphObject *QQuick3DParticleLineParticle::LineParticleUpdateNo
//      de::updateSpatialNode(QSSGRenderGraphObject *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_own_ZN28QQuick3DParticleLineParticle22LineParticleUpdateNode17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DParticleLineParticle::LineParticleUpdateNode *self,
    QSSGRenderGraphObject *node) {
  return self->QQuick3DParticleLineParticle::LineParticleUpdateNode::updateSpatialNode(
      node);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleLineParticle::LineParticleUpdateNode, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleLineParticle_LineParticleUpdateNode() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleLineParticle::LineParticleUpdateNode>());
}
