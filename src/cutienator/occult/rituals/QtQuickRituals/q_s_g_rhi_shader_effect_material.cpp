//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhishadereffectnode_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhishadereffectnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhishadereffectnode_p.h>
#include <QtQuick/private/qsgdefaultrendercontext_p.h>
#include <QtQuick/private/qsgrhisupport_p.h>
#include <QtQuick/qsgmaterialshader.h>
#include <QtQuick/qsgtextureprovider.h>
#include <QtQuick/private/qsgplaintexture_p.h>
#include <QtGui/rhi/qshaderdescription.h>
#include <QtQml/QQmlFile>
#include <QtGui/qquaternion.h>
#include <QtCore/QFile>
#include <QtCore/QFileSelector>
#include <QtCore/QMutexLocker>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 253, as local:qsgrhishadereffectnode.cpp:QSGRhiShaderEffectMaterialShader
class QSGRhiShaderEffectMaterialShader : public QSGMaterialShader
{
public:
    QSGRhiShaderEffectMaterialShader(const QSGRhiShaderEffectMaterial *material);

    bool updateUniformData(RenderState &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial) override;
    void updateSampledImage(RenderState &state, int binding, QSGTexture **texture, QSGMaterial *newMaterial, QSGMaterial *oldMaterial) override;
    bool updateGraphicsPipelineState(RenderState &state, GraphicsPipelineState *ps, QSGMaterial *newMaterial, QSGMaterial *oldMaterial) override;
};

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 263, as local:qsgrhishadereffectnode.cpp:QSGRhiShaderEffectMaterialShader::QSGRhiShaderEffectMaterialShader
inline QSGRhiShaderEffectMaterialShader::QSGRhiShaderEffectMaterialShader(const QSGRhiShaderEffectMaterial *material)
{
    setFlag(UpdatesGraphicsPipelineState, true);
    setShader(VertexStage, material->m_vertexShader);
    setShader(FragmentStage, material->m_fragmentShader);
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 277, as local:qsgrhishadereffectnode.cpp:fillUniformBlockMember
template<typename T>
static inline void fillUniformBlockMember(char *dst, const T *value, int valueCount, int fieldSizeBytes)
{
    const size_t valueBytes = sizeof(T) * valueCount;
    const size_t fieldBytes = fieldSizeBytes;
    if (valueBytes <= fieldBytes) {
        memcpy(dst, value, valueBytes);
        if (valueBytes < fieldBytes)
            memset(dst + valueBytes, 0, fieldBytes - valueBytes);
    } else {
        memcpy(dst, value, fieldBytes);
    }
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 453, as local:qsgrhishadereffectnode.cpp:QSGRhiShaderEffectMaterialShader::updateSampledImage
inline void QSGRhiShaderEffectMaterialShader::updateSampledImage(RenderState &state, int binding, QSGTexture **texture,
                                                          QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
{
    Q_UNUSED(oldMaterial);
    QSGRhiShaderEffectMaterial *mat = static_cast<QSGRhiShaderEffectMaterial *>(newMaterial);

    if (binding >= QSGRhiShaderEffectMaterial::MAX_BINDINGS)
        return;

    QSGTextureProvider *tp = mat->m_textureProviders.at(binding);
    if (tp) {
        if (QSGTexture *t = tp->texture()) {
            t->commitTextureOperations(state.rhi(), state.resourceUpdateBatch());

            if (t->isAtlasTexture() && !mat->m_geometryUsesTextureSubRect && !mat->usesSubRectUniform(binding)) {
                // Why the hassle with the batch: while removedFromAtlas() is
                // able to operate with its own resource update batch (which is
                // then committed immediately), that approach is wrong when the
                // atlas enqueued (in the updateRhiTexture() above) not yet
                // committed operations to state.resourceUpdateBatch()... The
                // only safe way then is to use the same batch the atlas'
                // updateRhiTexture() used.
                QSGTexture *newTexture = t->removedFromAtlas(state.resourceUpdateBatch());
                if (newTexture) {
                    t = newTexture;
                    t->commitTextureOperations(state.rhi(), state.resourceUpdateBatch());
                }
            }
            *texture = t;
            return;
        }
    }

    if (!mat->m_dummyTexture) {
        mat->m_dummyTexture = new QSGPlainTexture;
        mat->m_dummyTexture->setFiltering(QSGTexture::Nearest);
        mat->m_dummyTexture->setHorizontalWrapMode(QSGTexture::Repeat);
        mat->m_dummyTexture->setVerticalWrapMode(QSGTexture::Repeat);
        QImage img(128, 128, QImage::Format_ARGB32_Premultiplied);
        img.fill(0);
        mat->m_dummyTexture->setImage(img);
        mat->m_dummyTexture->commitTextureOperations(state.rhi(), state.resourceUpdateBatch());
    }
    *texture = mat->m_dummyTexture;
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 499, as local:qsgrhishadereffectnode.cpp:QSGRhiShaderEffectMaterialShader::updateGraphicsPipelineState
inline bool QSGRhiShaderEffectMaterialShader::updateGraphicsPipelineState(RenderState &state, GraphicsPipelineState *ps,
                                                                   QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
{
    Q_UNUSED(state);
    Q_UNUSED(oldMaterial);
    QSGRhiShaderEffectMaterial *mat = static_cast<QSGRhiShaderEffectMaterial *>(newMaterial);

    switch (mat->m_cullMode) {
    case QSGShaderEffectNode::FrontFaceCulling:
        ps->cullMode = GraphicsPipelineState::CullFront;
        return true;
    case QSGShaderEffectNode::BackFaceCulling:
        ps->cullMode = GraphicsPipelineState::CullBack;
        return true;
    default:
        return false;
    }
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 532, as local:qsgrhishadereffectnode.cpp:hasAtlasTexture
static bool hasAtlasTexture(const QList<QSGTextureProvider *> &textureProviders)
{
    for (QSGTextureProvider *tp : textureProviders) {
        if (tp && tp->texture() && tp->texture()->isAtlasTexture())
            return true;
    }
    return false;
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 593, as _ZNK26QSGRhiShaderEffectMaterial12createShaderEN20QSGRendererInterface10RenderModeE
inline QSGMaterialShader *QSGRhiShaderEffectMaterial::createShader(QSGRendererInterface::RenderMode renderMode) const
{
    Q_UNUSED(renderMode);
    return new QSGRhiShaderEffectMaterialShader(this);
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 588, as _ZNK26QSGRhiShaderEffectMaterial4typeEv
inline QSGMaterialType *QSGRhiShaderEffectMaterial::type() const
{
    return m_materialType;
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 599, as _ZN26QSGRhiShaderEffectMaterial22updateTextureProvidersEb
inline void QSGRhiShaderEffectMaterial::updateTextureProviders(bool layoutChange)
{
    if (layoutChange) {
        for (QSGTextureProvider *tp : std::as_const(m_textureProviders)) {
            if (tp) {
                QObject::disconnect(tp, SIGNAL(textureChanged()), m_node,
                                    SLOT(handleTextureChange()));
                QObject::disconnect(tp, SIGNAL(destroyed(QObject*)), m_node,
                                    SLOT(handleTextureProviderDestroyed(QObject*)));
            }
        }
        m_textureProviders.fill(nullptr, MAX_BINDINGS);
    }

    for (auto it = m_linker.m_samplers.constBegin(), itEnd = m_linker.m_samplers.constEnd(); it != itEnd; ++it) {
        const int binding = it.key();
        QQuickItem *source = qobject_cast<QQuickItem *>(qvariant_cast<QObject *>(it.value()));
        QSGTextureProvider *newProvider = source && source->isTextureProvider() ? source->textureProvider() : nullptr;
        if (binding >= MAX_BINDINGS) {
            qWarning("Sampler at binding %d exceeds the available ShaderEffect binding slots; ignored",
                     binding);
            continue;
        }
        QSGTextureProvider *&activeProvider(m_textureProviders[binding]);
        if (newProvider != activeProvider) {
            if (activeProvider) {
                QObject::disconnect(activeProvider, SIGNAL(textureChanged()), m_node,
                                    SLOT(handleTextureChange()));
                QObject::disconnect(activeProvider, SIGNAL(destroyed(QObject*)), m_node,
                                    SLOT(handleTextureProviderDestroyed(QObject*)));
            }
            if (newProvider) {
                Q_ASSERT_X(newProvider->thread() == QThread::currentThread(),
                           "QSGRhiShaderEffectMaterial::updateTextureProviders",
                           "Texture provider must belong to the rendering thread");
                QObject::connect(newProvider, SIGNAL(textureChanged()), m_node, SLOT(handleTextureChange()));
                QObject::connect(newProvider, SIGNAL(destroyed(QObject*)), m_node,
                                 SLOT(handleTextureProviderDestroyed(QObject*)));
            } else {
                const char *typeName = source ? source->metaObject()->className() : it.value().typeName();
                qWarning("ShaderEffect: Texture t%d is not assigned a valid texture provider (%s).",
                         binding, typeName);
            }
            activeProvider = newProvider;
        }
    }
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 270, as local:qsgrhishadereffectnode.cpp:qsg_premultiply_color
static inline QColor qsg_premultiply_color(const QColor &c)
{
    float r, g, b, a;
    c.getRgbF(&r, &g, &b, &a);
    return QColor::fromRgbF(r * a, g * a, b * a, a);
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 291, as local:qsgrhishadereffectnode.cpp:QSGRhiShaderEffectMaterialShader::updateUniformData
inline bool QSGRhiShaderEffectMaterialShader::updateUniformData(RenderState &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
{
    Q_UNUSED(oldMaterial);
    QSGRhiShaderEffectMaterial *mat = static_cast<QSGRhiShaderEffectMaterial *>(newMaterial);

    bool changed = false;
    QByteArray *buf = state.uniformData();

    for (auto it = mat->m_linker.m_constants.constBegin(), itEnd = mat->m_linker.m_constants.constEnd(); it != itEnd; ++it) {
        const int offset = it.key();
        char *dst = buf->data() + offset;
        const QSGRhiShaderLinker::Constant &c(it.value());
        if (c.specialType == QSGShaderEffectNode::VariableData::Opacity) {
            if (state.isOpacityDirty()) {
                const float f = state.opacity();
                fillUniformBlockMember<float>(dst, &f, 1, c.size);
                changed = true;
            }
        } else if (c.specialType == QSGShaderEffectNode::VariableData::Matrix) {
            if (state.isMatrixDirty()) {
                Q_ASSERT(state.projectionMatrixCount() == mat->viewCount());
                const int rendererViewCount = state.projectionMatrixCount();
                const int shaderMatrixCount = c.size / 64;
                if (shaderMatrixCount < mat->viewCount() && mat->viewCount() >= 2) {
                    qWarning("qt_Matrix uniform block member size is wrong: expected at least view_count * 64 bytes, "
                             "where view_count is %d, meaning %d bytes in total, but got only %d bytes. "
                             "This may be due to the ShaderEffect and its shaders not being multiview-capable, "
                             "or they are used with an unexpected render target. "
                             "Check if the shaders declare qt_Matrix as appropriate, "
                             "and if gl_ViewIndex is used correctly in the vertex shader.",
                             mat->viewCount(), mat->viewCount() * 64, c.size);
                }
                const int matrixCount = qMin(rendererViewCount, shaderMatrixCount);
                size_t offset = 0;
                for (int viewIndex = 0; viewIndex < matrixCount; ++viewIndex) {
                    const QMatrix4x4 m = state.combinedMatrix(viewIndex);
                    fillUniformBlockMember<float>(dst + offset, m.constData(), 16, 64);
                    offset += 64;
                }
                if (offset < c.size)
                    memset(dst + offset, 0, c.size - offset);
                changed = true;
            }
        } else if (c.specialType == QSGShaderEffectNode::VariableData::SubRect) {
            // vec4
            QRectF subRect(0, 0, 1, 1);
            const int binding = c.value.toInt(); // filled in by linkTextureSubRects
            if (binding < QSGRhiShaderEffectMaterial::MAX_BINDINGS) {
                if (QSGTextureProvider *tp = mat->m_textureProviders.at(binding)) {
                    if (QSGTexture *t = tp->texture())
                        subRect = t->normalizedTextureSubRect();
                }
            }
            const float f[4] = { float(subRect.x()), float(subRect.y()),
                                 float(subRect.width()), float(subRect.height()) };
            fillUniformBlockMember<float>(dst, f, 4, c.size);
        } else if (c.specialType == QSGShaderEffectNode::VariableData::None) {
            changed = true;
            switch (int(c.value.userType())) {
            case QMetaType::QColor: {
                const QColor v = qsg_premultiply_color(qvariant_cast<QColor>(c.value)).toRgb();
                const float f[4] = { float(v.redF()), float(v.greenF()), float(v.blueF()), float(v.alphaF()) };
                fillUniformBlockMember<float>(dst, f, 4, c.size);
                break;
            }
            case QMetaType::Float: {
                const float f = qvariant_cast<float>(c.value);
                fillUniformBlockMember<float>(dst, &f, 1, c.size);
                break;
            }
            case QMetaType::Double: {
                const float f = float(qvariant_cast<double>(c.value));
                fillUniformBlockMember<float>(dst, &f, 1, c.size);
                break;
            }
            case QMetaType::Int: {
                const qint32 i = c.value.toInt();
                fillUniformBlockMember<qint32>(dst, &i, 1, c.size);
                break;
            }
            case QMetaType::Bool: {
                const qint32 b = c.value.toBool();
                fillUniformBlockMember<qint32>(dst, &b, 1, c.size);
                break;
            }
            case QMetaType::QTransform: { // mat3
                const QTransform v = qvariant_cast<QTransform>(c.value);
                const float m[3][3] = {
                    { float(v.m11()), float(v.m12()), float(v.m13()) },
                    { float(v.m21()), float(v.m22()), float(v.m23()) },
                    { float(v.m31()), float(v.m32()), float(v.m33()) }
                };
                // stored as 4 floats per column, 1 unused
                memset(dst, 0, c.size);
                const size_t bytesPerColumn = 4 * sizeof(float);
                if (c.size >= bytesPerColumn)
                    fillUniformBlockMember<float>(dst, m[0], 3, 3 * sizeof(float));
                if (c.size >= 2 * bytesPerColumn)
                    fillUniformBlockMember<float>(dst + bytesPerColumn, m[1], 3, 3 * sizeof(float));
                if (c.size >= 3 * bytesPerColumn)
                    fillUniformBlockMember<float>(dst + 2 * bytesPerColumn, m[2], 3, 3 * sizeof(float));
                break;
            }
            case QMetaType::QSize:
            case QMetaType::QSizeF: { // vec2
                const QSizeF v = c.value.toSizeF();
                const float f[2] = { float(v.width()), float(v.height()) };
                fillUniformBlockMember<float>(dst, f, 2, c.size);
                break;
            }
            case QMetaType::QPoint:
            case QMetaType::QPointF: { // vec2
                const QPointF v = c.value.toPointF();
                const float f[2] = { float(v.x()), float(v.y()) };
                fillUniformBlockMember<float>(dst, f, 2, c.size);
                break;
            }
            case QMetaType::QRect:
            case QMetaType::QRectF: { // vec4
                const QRectF v = c.value.toRectF();
                const float f[4] = { float(v.x()), float(v.y()), float(v.width()), float(v.height()) };
                fillUniformBlockMember<float>(dst, f, 4, c.size);
                break;
            }
            case QMetaType::QVector2D: { // vec2
                const QVector2D v = qvariant_cast<QVector2D>(c.value);
                const float f[2] = { float(v.x()), float(v.y()) };
                fillUniformBlockMember<float>(dst, f, 2, c.size);
                break;
            }
            case QMetaType::QVector3D: { // vec3
                const QVector3D v = qvariant_cast<QVector3D>(c.value);
                const float f[3] = { float(v.x()), float(v.y()), float(v.z()) };
                fillUniformBlockMember<float>(dst, f, 3, c.size);
                break;
            }
            case QMetaType::QVector4D: { // vec4
                const QVector4D v = qvariant_cast<QVector4D>(c.value);
                const float f[4] = { float(v.x()), float(v.y()), float(v.z()), float(v.w()) };
                fillUniformBlockMember<float>(dst, f, 4, c.size);
                break;
            }
            case QMetaType::QQuaternion: { // vec4
                const QQuaternion v = qvariant_cast<QQuaternion>(c.value);
                const float f[4] = { float(v.x()), float(v.y()), float(v.z()), float(v.scalar()) };
                fillUniformBlockMember<float>(dst, f, 4, c.size);
                break;
            }
            case QMetaType::QMatrix4x4: { // mat4
                const QMatrix4x4 m = qvariant_cast<QMatrix4x4>(c.value);
                fillUniformBlockMember<float>(dst, m.constData(), 16, c.size);
                break;
            }
            default:
                break;
            }
        }
    }

    return changed;
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgrhishadereffectnode.cpp, line 541, as _ZNK26QSGRhiShaderEffectMaterial7compareEPK11QSGMaterial
inline int QSGRhiShaderEffectMaterial::compare(const QSGMaterial *other) const
{
    Q_ASSERT(other && type() == other->type());
    const QSGRhiShaderEffectMaterial *o = static_cast<const QSGRhiShaderEffectMaterial *>(other);

    if (int diff = m_cullMode - o->m_cullMode)
        return diff;

    if (int diff = m_textureProviders.size() - o->m_textureProviders.size())
        return diff;

    if (m_linker.m_constants != o->m_linker.m_constants)
        return 1;

    if (hasAtlasTexture(m_textureProviders) && !m_geometryUsesTextureSubRect)
        return -1;

    if (hasAtlasTexture(o->m_textureProviders) && !o->m_geometryUsesTextureSubRect)
        return 1;

    for (int binding = 0, count = m_textureProviders.size(); binding != count; ++binding) {
        QSGTextureProvider *tp1 = m_textureProviders.at(binding);
        QSGTextureProvider *tp2 = o->m_textureProviders.at(binding);
        if (tp1 && tp2) {
            QSGTexture *t1 = tp1->texture();
            QSGTexture *t2 = tp2->texture();
            if (t1 && t2) {
                const qint64 diff = t1->comparisonKey() - t2->comparisonKey();
                if (diff != 0)
                    return diff < 0 ? -1 : 1;
            } else {
                if (!t1 && t2)
                    return -1;
                if (t1 && !t2)
                    return 1;
            }
        } else {
            if (!tp1 && tp2)
                return -1;
            if (tp1 && !tp2)
                return 1;
        }
    }

    return 0;
}
//  -----------------------------------------------------------------------

//  A QSGRhiShaderEffectMaterial that Python can take functions over in. Every QSGRhiShaderEffectMaterial
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSGRhiShaderEffectMaterialCall0)(const void *, const QSGMaterial *, int *);
typedef void * (*CuteQSGRhiShaderEffectMaterialCall1)(const void *, int *);
typedef void * (*CuteQSGRhiShaderEffectMaterialCall2)(const void *, int, int *);
class CuteQSGRhiShaderEffectMaterial : public QSGRhiShaderEffectMaterial {
public:
  using QSGRhiShaderEffectMaterial::QSGRhiShaderEffectMaterial;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK11QSGMaterial7compareEPKS_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QSGMaterial4typeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QSGMaterial12createShaderEN20QSGRendererInterface10RenderModeE")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  int QSGRhiShaderEffectMaterial::compare(const QSGMaterial *other)
  //      const
  int compare(const QSGMaterial *other) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSGRhiShaderEffectMaterialCall0 call = reinterpret_cast<CuteQSGRhiShaderEffectMaterialCall0>(taken[0]);
      int given = call(this, other, &handled);
      if (handled) return given;
    }
    return QSGRhiShaderEffectMaterial::compare(other);
  }

  //  QSGMaterialType *QSGRhiShaderEffectMaterial::type() const
  QSGMaterialType *type() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSGRhiShaderEffectMaterialCall1 call = reinterpret_cast<CuteQSGRhiShaderEffectMaterialCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGMaterialType *>(given);
    }
    return QSGRhiShaderEffectMaterial::type();
  }

  //  QSGMaterialShader *QSGRhiShaderEffectMaterial::createShader(QSGRender
  //      erInterface::RenderMode renderMode) const
  QSGMaterialShader *createShader(
      QSGRendererInterface::RenderMode renderMode) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSGRhiShaderEffectMaterialCall2 call = reinterpret_cast<CuteQSGRhiShaderEffectMaterialCall2>(taken[2]);
      void * given = call(this, static_cast<int>(renderMode), &handled);
      if (handled) return static_cast<QSGMaterialShader *>(given);
    }
    return QSGRhiShaderEffectMaterial::createShader(renderMode);
  }
};

//  int QSGRhiShaderEffectMaterial::compare(const QSGMaterial *other) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QSGRhiShaderEffectMaterial7compareEPK11QSGMaterial(
    const QSGRhiShaderEffectMaterial *self,
    const QSGMaterial *other) {
  return self->compare(other);
}

//  QSGMaterialType *QSGRhiShaderEffectMaterial::type() const
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_ZNK26QSGRhiShaderEffectMaterial4typeEv(
    const QSGRhiShaderEffectMaterial *self) {
  return self->type();
}

//  QSGMaterialShader *QSGRhiShaderEffectMaterial::createShader(QSGRendererIn
//      terface::RenderMode renderMode) const
extern "C" Q_DECL_EXPORT
QSGMaterialShader *ritual_ZNK26QSGRhiShaderEffectMaterial12createShaderEN20QSGRendererInterface10RenderModeE(
    const QSGRhiShaderEffectMaterial *self,
    QSGRendererInterface::RenderMode renderMode) {
  return self->createShader(renderMode);
}

//  void QSGRhiShaderEffectMaterial::updateTextureProviders(bool
//      layoutChange)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGRhiShaderEffectMaterial22updateTextureProvidersEb(
    QSGRhiShaderEffectMaterial *self,
    bool layoutChange) {
  self->updateTextureProviders(layoutChange);
}

//  bool QSGRhiShaderEffectMaterial::usesSubRectUniform(int binding) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSGRhiShaderEffectMaterial18usesSubRectUniformEi(
    const QSGRhiShaderEffectMaterial *self,
    int binding) {
  return self->usesSubRectUniform(binding);
}

//  a Python function taken by a CuteQSGRhiShaderEffectMaterial, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGRhiShaderEffectMaterial(
    QSGRhiShaderEffectMaterial *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGRhiShaderEffectMaterial *>(self)->take(key, call);
}

//  QSGMaterialType *QSGRhiShaderEffectMaterial::type() const
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_own_ZNK26QSGRhiShaderEffectMaterial4typeEv(
    const QSGRhiShaderEffectMaterial *self) {
  return self->QSGRhiShaderEffectMaterial::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/rhi/qshader.h>
#include <QtCore/qlist.h>

//  reads the data member QSGRhiShaderEffectNode *
//      QSGRhiShaderEffectMaterial::m_node
extern "C" Q_DECL_EXPORT
QSGRhiShaderEffectNode *ritual_get_26QSGRhiShaderEffectMaterial6m_node(
    QSGRhiShaderEffectMaterial *self) {
  return self->m_node;
}

//  writes the data member QSGRhiShaderEffectNode *
//      QSGRhiShaderEffectMaterial::m_node
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial6m_node(
    QSGRhiShaderEffectMaterial *self,
    QSGRhiShaderEffectNode *value) {
  self->m_node = value;
}

//  reads the data member QSGMaterialType *
//      QSGRhiShaderEffectMaterial::m_materialType
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_get_26QSGRhiShaderEffectMaterial14m_materialType(
    QSGRhiShaderEffectMaterial *self) {
  return self->m_materialType;
}

//  writes the data member QSGMaterialType *
//      QSGRhiShaderEffectMaterial::m_materialType
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial14m_materialType(
    QSGRhiShaderEffectMaterial *self,
    QSGMaterialType *value) {
  self->m_materialType = value;
}

//  reads the data member void *
//      QSGRhiShaderEffectMaterial::m_materialTypeCacheKey
extern "C" Q_DECL_EXPORT
void *ritual_get_26QSGRhiShaderEffectMaterial22m_materialTypeCacheKey(
    QSGRhiShaderEffectMaterial *self) {
  return self->m_materialTypeCacheKey;
}

//  writes the data member void *
//      QSGRhiShaderEffectMaterial::m_materialTypeCacheKey
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial22m_materialTypeCacheKey(
    QSGRhiShaderEffectMaterial *self,
    void *value) {
  self->m_materialTypeCacheKey = value;
}

//  reads the data member QSGRhiShaderLinker
//      QSGRhiShaderEffectMaterial::m_linker
extern "C" Q_DECL_EXPORT
QSGRhiShaderLinker *ritual_get_26QSGRhiShaderEffectMaterial8m_linker(
    QSGRhiShaderEffectMaterial *self) {
  return &self->m_linker;
}

//  writes the data member QSGRhiShaderLinker
//      QSGRhiShaderEffectMaterial::m_linker
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial8m_linker(
    QSGRhiShaderEffectMaterial *self,
    const QSGRhiShaderLinker *value) {
  self->m_linker = *value;
}

//  reads the data member QList<QSGTextureProvider *>
//      QSGRhiShaderEffectMaterial::m_textureProviders
extern "C" Q_DECL_EXPORT
QList<QSGTextureProvider *> *ritual_get_26QSGRhiShaderEffectMaterial18m_textureProviders(
    QSGRhiShaderEffectMaterial *self) {
  return &self->m_textureProviders;
}

//  writes the data member QList<QSGTextureProvider *>
//      QSGRhiShaderEffectMaterial::m_textureProviders
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial18m_textureProviders(
    QSGRhiShaderEffectMaterial *self,
    const QList<QSGTextureProvider *> *value) {
  self->m_textureProviders = *value;
}

//  reads the data member bool
//      QSGRhiShaderEffectMaterial::m_geometryUsesTextureSubRect
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSGRhiShaderEffectMaterial28m_geometryUsesTextureSubRect(
    QSGRhiShaderEffectMaterial *self) {
  return self->m_geometryUsesTextureSubRect;
}

//  writes the data member bool
//      QSGRhiShaderEffectMaterial::m_geometryUsesTextureSubRect
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial28m_geometryUsesTextureSubRect(
    QSGRhiShaderEffectMaterial *self,
    bool value) {
  self->m_geometryUsesTextureSubRect = value;
}

//  reads the data member QSGShaderEffectNode::CullMode
//      QSGRhiShaderEffectMaterial::m_cullMode
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::CullMode ritual_get_26QSGRhiShaderEffectMaterial10m_cullMode(
    QSGRhiShaderEffectMaterial *self) {
  return self->m_cullMode;
}

//  writes the data member QSGShaderEffectNode::CullMode
//      QSGRhiShaderEffectMaterial::m_cullMode
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial10m_cullMode(
    QSGRhiShaderEffectMaterial *self,
    QSGShaderEffectNode::CullMode value) {
  self->m_cullMode = value;
}

//  reads the data member bool
//      QSGRhiShaderEffectMaterial::m_hasCustomVertexShader
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSGRhiShaderEffectMaterial23m_hasCustomVertexShader(
    QSGRhiShaderEffectMaterial *self) {
  return self->m_hasCustomVertexShader;
}

//  writes the data member bool
//      QSGRhiShaderEffectMaterial::m_hasCustomVertexShader
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial23m_hasCustomVertexShader(
    QSGRhiShaderEffectMaterial *self,
    bool value) {
  self->m_hasCustomVertexShader = value;
}

//  reads the data member bool
//      QSGRhiShaderEffectMaterial::m_hasCustomFragmentShader
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSGRhiShaderEffectMaterial25m_hasCustomFragmentShader(
    QSGRhiShaderEffectMaterial *self) {
  return self->m_hasCustomFragmentShader;
}

//  writes the data member bool
//      QSGRhiShaderEffectMaterial::m_hasCustomFragmentShader
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial25m_hasCustomFragmentShader(
    QSGRhiShaderEffectMaterial *self,
    bool value) {
  self->m_hasCustomFragmentShader = value;
}

//  reads the data member QShader QSGRhiShaderEffectMaterial::m_vertexShader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_26QSGRhiShaderEffectMaterial14m_vertexShader(
    QSGRhiShaderEffectMaterial *self) {
  return &self->m_vertexShader;
}

//  writes the data member QShader QSGRhiShaderEffectMaterial::m_vertexShader
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial14m_vertexShader(
    QSGRhiShaderEffectMaterial *self,
    const QShader *value) {
  self->m_vertexShader = *value;
}

//  reads the data member QShader
//      QSGRhiShaderEffectMaterial::m_fragmentShader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_26QSGRhiShaderEffectMaterial16m_fragmentShader(
    QSGRhiShaderEffectMaterial *self) {
  return &self->m_fragmentShader;
}

//  writes the data member QShader
//      QSGRhiShaderEffectMaterial::m_fragmentShader
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial16m_fragmentShader(
    QSGRhiShaderEffectMaterial *self,
    const QShader *value) {
  self->m_fragmentShader = *value;
}

//  reads the data member QSGPlainTexture *
//      QSGRhiShaderEffectMaterial::m_dummyTexture
extern "C" Q_DECL_EXPORT
QSGPlainTexture *ritual_get_26QSGRhiShaderEffectMaterial14m_dummyTexture(
    QSGRhiShaderEffectMaterial *self) {
  return self->m_dummyTexture;
}

//  writes the data member QSGPlainTexture *
//      QSGRhiShaderEffectMaterial::m_dummyTexture
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGRhiShaderEffectMaterial14m_dummyTexture(
    QSGRhiShaderEffectMaterial *self,
    QSGPlainTexture *value) {
  self->m_dummyTexture = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGRhiShaderEffectMaterial, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRhiShaderEffectMaterial() {
  return new QMetaType(QMetaType::fromType<QSGRhiShaderEffectMaterial>());
}
