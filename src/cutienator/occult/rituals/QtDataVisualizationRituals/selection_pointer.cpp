//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/selectionpointer_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'SelectionPointer' is
//  pasted in, cut from what the moc of Qt 6.12.0 writes for its header: Qt's
//  library keeps it to itself; added are 1 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/selectionpointer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qrect.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtDataVisualization/private/shaderhelper_p.h>
#include <QtOpenGL/QOpenGLShader>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtGui/QImage>
#include <QtGui/QPainter>
#include <QtCore/QTime>
#include <QtDataVisualization/private/labelitem_p.h>
#include <QtDataVisualization/private/drawer_p.h>
#include <QtDataVisualization/private/shaderhelper_p.h>
#include <QtDataVisualization/private/surfaceobject_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/abstract3drenderer_p.h>
#include <QtDataVisualization/private/scatterpointbufferhelper_p.h>
#include <QtGui/QMatrix4x4>
#include <QtGui/qquaternion.h>
#include <QtCore/qmath.h>
#include <QtDataVisualization/private/selectionpointer_p.h>
#include <QtDataVisualization/private/shaderhelper_p.h>
#include <QtDataVisualization/private/objecthelper_p.h>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/q3dcamera_p.h>
#include <QtDataVisualization/private/utils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 13, as local:selectionpointer.cpp:spSliceUnits
const GLfloat spSliceUnits = 2.5;

//  from QtDataVisualization__SelectionPointer.cpp, line 1, as moc:SelectionPointer
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN16SelectionPointerE_t {};
} // unnamed namespace

template <> constexpr inline auto SelectionPointer::qt_create_metaobjectdata<qt_meta_tag_ZN16SelectionPointerE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "SelectionPointer"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<SelectionPointer, qt_meta_tag_ZN16SelectionPointerE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject SelectionPointer::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN16SelectionPointerE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN16SelectionPointerE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN16SelectionPointerE_t>.metaTypes,
    nullptr
} };

void SelectionPointer::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<SelectionPointer *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *SelectionPointer::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *SelectionPointer::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN16SelectionPointerE_t>.strings))
        return static_cast<void*>(this);
    if (!strcmp(_clname, "QOpenGLFunctions"))
        return static_cast< QOpenGLFunctions*>(this);
    return QObject::qt_metacast(_clname);
}

int SelectionPointer::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 62, as _ZN12ShaderHelperD1Ev
inline ShaderHelper::~ShaderHelper()
{
    delete m_program;
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 37, as _ZN13TextureHelperD1Ev
inline TextureHelper::~TextureHelper()
{
#if !QT_CONFIG(opengles2)
    delete m_openGlFunctions_2_1;
#endif
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 14, as _ZN9LabelItemD1Ev
inline LabelItem::~LabelItem()
{
    clear();
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 81, as _ZN12ShaderHelper10initializeEv
inline void ShaderHelper::initialize()
{
    if (m_program)
        delete m_program;
    m_program = new QOpenGLShaderProgram(m_caller);
    if (!m_program->addShaderFromSourceFile(QOpenGLShader::Vertex, m_vertexShaderFile))
        qFatal("Compiling Vertex shader failed");
    if (!m_program->addShaderFromSourceFile(QOpenGLShader::Fragment, m_fragmentShaderFile))
        qFatal("Compiling Fragment shader failed");

    if (!m_program->link()) {
        qWarning() << "Unable to link shader program:" <<
                      m_vertexShaderFile << m_fragmentShaderFile;
        return;
    }

    m_positionAttr = m_program->attributeLocation("vertexPosition_mdl");
    m_normalAttr = m_program->attributeLocation("vertexNormal_mdl");
    m_uvAttr = m_program->attributeLocation("vertexUV");

    m_mvpMatrixUniform = m_program->uniformLocation("MVP");
    m_viewMatrixUniform = m_program->uniformLocation("V");
    m_modelMatrixUniform = m_program->uniformLocation("M");
    m_invTransModelMatrixUniform = m_program->uniformLocation("itM");
    m_depthMatrixUniform = m_program->uniformLocation("depthMVP");
    m_lightPositionUniform = m_program->uniformLocation("lightPosition_wrld");
    m_lightStrengthUniform = m_program->uniformLocation("lightStrength");
    m_ambientStrengthUniform = m_program->uniformLocation("ambientStrength");
    m_shadowQualityUniform = m_program->uniformLocation("shadowQuality");
    m_colorUniform = m_program->uniformLocation("color_mdl");
    m_textureUniform = m_program->uniformLocation("textureSampler");
    m_shadowUniform = m_program->uniformLocation("shadowMap");
    m_gradientMinUniform = m_program->uniformLocation("gradMin");
    m_gradientHeightUniform = m_program->uniformLocation("gradHeight");
    m_lightColorUniform = m_program->uniformLocation("lightColor");
    m_volumeSliceIndicesUniform = m_program->uniformLocation("volumeSliceIndices");
    m_colorIndexUniform = m_program->uniformLocation("colorIndex");
    m_cameraPositionRelativeToModelUniform = m_program->uniformLocation("cameraPositionRelativeToModel");
    m_color8BitUniform = m_program->uniformLocation("color8Bit");
    m_textureDimensionsUniform = m_program->uniformLocation("textureDimensions");
    m_sampleCountUniform = m_program->uniformLocation("sampleCount");
    m_alphaMultiplierUniform = m_program->uniformLocation("alphaMultiplier");
    m_preserveOpacityUniform = m_program->uniformLocation("preserveOpacity");
    m_minBoundsUniform = m_program->uniformLocation("minBounds");
    m_maxBoundsUniform = m_program->uniformLocation("maxBounds");
    m_sliceFrameWidthUniform = m_program->uniformLocation("sliceFrameWidth");
    m_initialized = true;
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 18, as _ZN12ShaderHelperC1EP7QObjectRK7QStringS4_S4_S4_
inline ShaderHelper::ShaderHelper(QObject *parent,
                           const QString &vertexShader,
                           const QString &fragmentShader,
                           const QString &texture,
                           const QString &depthTexture)
    : m_caller(parent),
      m_program(0),
      m_vertexShaderFile(vertexShader),
      m_fragmentShaderFile(fragmentShader),
      m_textureFile(texture),
      m_depthTextureFile(depthTexture),
      m_positionAttr(0),
      m_uvAttr(0),
      m_normalAttr(0),
      m_colorUniform(0),
      m_viewMatrixUniform(0),
      m_modelMatrixUniform(0),
      m_invTransModelMatrixUniform(0),
      m_depthMatrixUniform(0),
      m_mvpMatrixUniform(0),
      m_lightPositionUniform(0),
      m_lightStrengthUniform(0),
      m_ambientStrengthUniform(0),
      m_shadowQualityUniform(0),
      m_textureUniform(0),
      m_shadowUniform(0),
      m_gradientMinUniform(0),
      m_gradientHeightUniform(0),
      m_lightColorUniform(0),
      m_volumeSliceIndicesUniform(0),
      m_colorIndexUniform(0),
      m_cameraPositionRelativeToModelUniform(0),
      m_color8BitUniform(0),
      m_textureDimensionsUniform(0),
      m_sampleCountUniform(0),
      m_alphaMultiplierUniform(0),
      m_preserveOpacityUniform(0),
      m_minBoundsUniform(0),
      m_maxBoundsUniform(0),
      m_sliceFrameWidthUniform(0),
      m_initialized(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/engine/drawer.cpp, line 54, as _ZN6Drawer16initializeOpenGLEv
inline void Drawer::initializeOpenGL()
{
    initializeOpenGLFunctions();
    if (!m_textureHelper)
        m_textureHelper = new TextureHelper();
}

//  from ../qtdatavis3d/src/datavisualization/engine/drawer.cpp, line 407, as _ZN6Drawer17generateLabelItemER9LabelItemRK7QStringi
inline void Drawer::generateLabelItem(LabelItem &item, const QString &text, int widestLabel)
{
    initializeOpenGL();

    item.clear();

    if (!text.isEmpty()) {
        // Create labels
        // Print label into a QImage using QPainter
        QImage label = Utils::printTextToImage(m_theme->font(),
                                               text,
                                               m_theme->labelBackgroundColor(),
                                               m_theme->labelTextColor(),
                                               m_theme->isLabelBackgroundEnabled(),
                                               m_theme->isLabelBorderEnabled(),
                                               widestLabel);

        // Set label size
        item.setSize(label.size());
        // Insert text texture into label (also deletes the old texture)
        item.setTextureId(m_textureHelper->create2DTexture(label, true, true));
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 8, as _ZN9LabelItemC1Ev
inline LabelItem::LabelItem()
    : m_size(QSize(0, 0)),
      m_textureId(0)
{
}

//  from ../qtdatavis3d/src/datavisualization/engine/drawer.cpp, line 68, as _ZNK6Drawer5themeEv
inline Q3DTheme *Drawer::theme() const
{
    return m_theme;
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 292, as _ZN12ShaderHelper10lightColorEv
inline GLint ShaderHelper::lightColor()
{
    if (!m_initialized)
        qFatal("Shader not initialized");
    return m_lightColorUniform;
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 40, as _ZN9LabelItem5clearEv
inline void LabelItem::clear()
{
    if (m_textureId && QOpenGLContext::currentContext())
        QOpenGLContext::currentContext()->functions()->glDeleteTextures(1, &m_textureId);
    m_textureId = 0;
    m_size = QSize(0, 0);
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 44, as _ZN13TextureHelper15create2DTextureERK6QImagebbbb
inline GLuint TextureHelper::create2DTexture(const QImage &image, bool useTrilinearFiltering,
                                      bool convert, bool smoothScale, bool clampY)
{
    if (image.isNull())
        return 0;

    QImage texImage = image;

    if (Utils::isOpenGLES()) {
        GLuint imageWidth = Utils::getNearestPowerOfTwo(image.width());
        GLuint imageHeight = Utils::getNearestPowerOfTwo(image.height());
        if (smoothScale) {
            texImage = image.scaled(imageWidth, imageHeight, Qt::IgnoreAspectRatio,
                                    Qt::SmoothTransformation);
        } else {
            texImage = image.scaled(imageWidth, imageHeight, Qt::IgnoreAspectRatio);
        }
    }

    GLuint textureId;
    glGenTextures(1, &textureId);
    glBindTexture(GL_TEXTURE_2D, textureId);
    if (convert)
        texImage = convertToGLFormat(texImage);
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, texImage.width(), texImage.height(),
                 0, GL_RGBA, GL_UNSIGNED_BYTE, texImage.bits());
    if (smoothScale)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);
    else
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST);
    if (useTrilinearFiltering) {
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR);
        glGenerateMipmap(GL_TEXTURE_2D);
    } else {
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST);
    }
    if (clampY)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE);
    glBindTexture(GL_TEXTURE_2D, 0);

    return textureId;
}

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 33, as _ZN16SelectionPointerD1Ev
inline SelectionPointer::~SelectionPointer()
{
    delete m_labelShader;
    delete m_pointShader;
    delete m_textureHelper;
}

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 208, as _ZN16SelectionPointer11setPositionERK9QVector3D
inline void SelectionPointer::setPosition(const QVector3D &position)
{
    m_position = position;
}

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 237, as _ZN16SelectionPointer16setPointerObjectEP12ObjectHelper
inline void SelectionPointer::setPointerObject(ObjectHelper *object)
{
    m_pointObj = object;
}

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 242, as _ZN16SelectionPointer14setLabelObjectEP12ObjectHelper
inline void SelectionPointer::setLabelObject(ObjectHelper *object)
{
    m_labelObj = object;
}

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 253, as _ZN16SelectionPointer18updateBoundingRectERK5QRect
inline void SelectionPointer::updateBoundingRect(const QRect &rect)
{
    m_mainViewPort = rect;
}

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 50, as _ZN16SelectionPointer11updateSceneEP8Q3DScene
inline void SelectionPointer::updateScene(Q3DScene *scene)
{
    m_cachedScene = scene;
}

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 213, as _ZN16SelectionPointer15updateSliceDataEbf
inline void SelectionPointer::updateSliceData(bool sliceActivated, GLfloat autoScaleAdjustment)
{
    m_cachedIsSlicingActivated = sliceActivated;
    m_autoScaleAdjustment = autoScaleAdjustment;
}

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 219, as _ZN16SelectionPointer17setHighlightColorERK9QVector4D
inline void SelectionPointer::setHighlightColor(const QVector4D &colorVector)
{
    m_highlightColor = colorVector;
}

//  from ../qtdatavis3d/src/datavisualization/engine/selectionpointer.cpp, line 224, as _ZN16SelectionPointer11setRotationERK11QQuaternion
inline void SelectionPointer::setRotation(const QQuaternion &rotation)
{
    m_rotation = rotation;
}
//  -----------------------------------------------------------------------

//  A SelectionPointer that Python can take functions over in. Every SelectionPointer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteSelectionPointerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteSelectionPointerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSelectionPointerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSelectionPointerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSelectionPointerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSelectionPointerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSelectionPointerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteSelectionPointer : public SelectionPointer {
public:
  using SelectionPointer::SelectionPointer;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteSelectionPointerCall0 call = reinterpret_cast<CuteSelectionPointerCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteSelectionPointerCall1 call = reinterpret_cast<CuteSelectionPointerCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteSelectionPointerCall2 call = reinterpret_cast<CuteSelectionPointerCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteSelectionPointerCall3 call = reinterpret_cast<CuteSelectionPointerCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteSelectionPointerCall4 call = reinterpret_cast<CuteSelectionPointerCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteSelectionPointerCall5 call = reinterpret_cast<CuteSelectionPointerCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteSelectionPointerCall6 call = reinterpret_cast<CuteSelectionPointerCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : SelectionPointer::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return SelectionPointer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *SelectionPointer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16SelectionPointer10metaObjectEv(
    const SelectionPointer *self) {
  return self->metaObject();
}

//  void *SelectionPointer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16SelectionPointer11qt_metacastEPKc(
    SelectionPointer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int SelectionPointer::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16SelectionPointer11qt_metacallEN11QMetaObject4CallEiPPv(
    SelectionPointer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString SelectionPointer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16SelectionPointer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(SelectionPointer::tr(s, c, n));
}

//  SelectionPointer::~SelectionPointer()
extern "C" Q_DECL_EXPORT
void ritual_ZN16SelectionPointerD1Ev(SelectionPointer *self) {
  delete self;
}

//  void SelectionPointer::setPosition(const QVector3D &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN16SelectionPointer11setPositionERK9QVector3D(
    SelectionPointer *self,
    const QVector3D *position) {
  self->setPosition(*position);
}

//  void SelectionPointer::setPointerObject(ObjectHelper *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN16SelectionPointer16setPointerObjectEP12ObjectHelper(
    SelectionPointer *self,
    ObjectHelper *object) {
  self->setPointerObject(object);
}

//  void SelectionPointer::setLabelObject(ObjectHelper *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN16SelectionPointer14setLabelObjectEP12ObjectHelper(
    SelectionPointer *self,
    ObjectHelper *object) {
  self->setLabelObject(object);
}

//  void SelectionPointer::updateBoundingRect(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN16SelectionPointer18updateBoundingRectERK5QRect(
    SelectionPointer *self,
    const QRect *rect) {
  self->updateBoundingRect(*rect);
}

//  void SelectionPointer::updateScene(Q3DScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_ZN16SelectionPointer11updateSceneEP8Q3DScene(
    SelectionPointer *self,
    Q3DScene *scene) {
  self->updateScene(scene);
}

//  void SelectionPointer::updateSliceData(bool sliceActivated, GLfloat
//      autoScaleAdjustment)
extern "C" Q_DECL_EXPORT
void ritual_ZN16SelectionPointer15updateSliceDataEbf(
    SelectionPointer *self,
    bool sliceActivated,
    GLfloat autoScaleAdjustment) {
  self->updateSliceData(sliceActivated, autoScaleAdjustment);
}

//  void SelectionPointer::setHighlightColor(const QVector4D &colorVector)
extern "C" Q_DECL_EXPORT
void ritual_ZN16SelectionPointer17setHighlightColorERK9QVector4D(
    SelectionPointer *self,
    const QVector4D *colorVector) {
  self->setHighlightColor(*colorVector);
}

//  void SelectionPointer::setRotation(const QQuaternion &rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN16SelectionPointer11setRotationERK11QQuaternion(
    SelectionPointer *self,
    const QQuaternion *rotation) {
  self->setRotation(*rotation);
}

//  SelectionPointer as the QOpenGLFunctions it is built on
extern "C" Q_DECL_EXPORT
QOpenGLFunctions *ritual_cast_SelectionPointer_QOpenGLFunctions(
    SelectionPointer *self) {
  return static_cast<QOpenGLFunctions *>(self);
}

//  a Python function taken by a CuteSelectionPointer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_SelectionPointer(
    SelectionPointer *self,
    const char *key,
    void *call) {
  return static_cast<CuteSelectionPointer *>(self)->take(key, call);
}

//  the method list moc wrote for SelectionPointer, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_SelectionPointer() {
  return &SelectionPointer::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ShaderHelper * SelectionPointer::m_labelShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_16SelectionPointer13m_labelShader(
    SelectionPointer *self) {
  return self->m_labelShader;
}

//  writes the data member ShaderHelper * SelectionPointer::m_labelShader
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer13m_labelShader(
    SelectionPointer *self,
    ShaderHelper *value) {
  self->m_labelShader = value;
}

//  reads the data member ShaderHelper * SelectionPointer::m_pointShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_16SelectionPointer13m_pointShader(
    SelectionPointer *self) {
  return self->m_pointShader;
}

//  writes the data member ShaderHelper * SelectionPointer::m_pointShader
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer13m_pointShader(
    SelectionPointer *self,
    ShaderHelper *value) {
  self->m_pointShader = value;
}

//  reads the data member ObjectHelper * SelectionPointer::m_labelObj
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_get_16SelectionPointer10m_labelObj(
    SelectionPointer *self) {
  return self->m_labelObj;
}

//  writes the data member ObjectHelper * SelectionPointer::m_labelObj
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer10m_labelObj(
    SelectionPointer *self,
    ObjectHelper *value) {
  self->m_labelObj = value;
}

//  reads the data member ObjectHelper * SelectionPointer::m_pointObj
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_get_16SelectionPointer10m_pointObj(
    SelectionPointer *self) {
  return self->m_pointObj;
}

//  writes the data member ObjectHelper * SelectionPointer::m_pointObj
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer10m_pointObj(
    SelectionPointer *self,
    ObjectHelper *value) {
  self->m_pointObj = value;
}

//  reads the data member TextureHelper * SelectionPointer::m_textureHelper
extern "C" Q_DECL_EXPORT
TextureHelper *ritual_get_16SelectionPointer15m_textureHelper(
    SelectionPointer *self) {
  return self->m_textureHelper;
}

//  writes the data member TextureHelper * SelectionPointer::m_textureHelper
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer15m_textureHelper(
    SelectionPointer *self,
    TextureHelper *value) {
  self->m_textureHelper = value;
}

//  reads the data member Q3DTheme * SelectionPointer::m_cachedTheme
extern "C" Q_DECL_EXPORT
Q3DTheme *ritual_get_16SelectionPointer13m_cachedTheme(
    SelectionPointer *self) {
  return self->m_cachedTheme;
}

//  writes the data member Q3DTheme * SelectionPointer::m_cachedTheme
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer13m_cachedTheme(
    SelectionPointer *self,
    Q3DTheme *value) {
  self->m_cachedTheme = value;
}

//  reads the data member bool SelectionPointer::m_labelBackground
extern "C" Q_DECL_EXPORT
bool ritual_get_16SelectionPointer17m_labelBackground(
    SelectionPointer *self) {
  return self->m_labelBackground;
}

//  writes the data member bool SelectionPointer::m_labelBackground
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer17m_labelBackground(
    SelectionPointer *self,
    bool value) {
  self->m_labelBackground = value;
}

//  reads the data member Drawer * SelectionPointer::m_drawer
extern "C" Q_DECL_EXPORT
Drawer *ritual_get_16SelectionPointer8m_drawer(SelectionPointer *self) {
  return self->m_drawer;
}

//  writes the data member Drawer * SelectionPointer::m_drawer
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer8m_drawer(
    SelectionPointer *self,
    Drawer *value) {
  self->m_drawer = value;
}

//  reads the data member QRect SelectionPointer::m_mainViewPort
extern "C" Q_DECL_EXPORT
QRect *ritual_get_16SelectionPointer14m_mainViewPort(
    SelectionPointer *self) {
  return &self->m_mainViewPort;
}

//  writes the data member QRect SelectionPointer::m_mainViewPort
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer14m_mainViewPort(
    SelectionPointer *self,
    const QRect *value) {
  self->m_mainViewPort = *value;
}

//  reads the data member QVector3D SelectionPointer::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_16SelectionPointer10m_position(
    SelectionPointer *self) {
  return &self->m_position;
}

//  writes the data member QVector3D SelectionPointer::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer10m_position(
    SelectionPointer *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member Q3DScene * SelectionPointer::m_cachedScene
extern "C" Q_DECL_EXPORT
Q3DScene *ritual_get_16SelectionPointer13m_cachedScene(
    SelectionPointer *self) {
  return self->m_cachedScene;
}

//  writes the data member Q3DScene * SelectionPointer::m_cachedScene
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer13m_cachedScene(
    SelectionPointer *self,
    Q3DScene *value) {
  self->m_cachedScene = value;
}

//  reads the data member QString SelectionPointer::m_label
extern "C" Q_DECL_EXPORT
QString *ritual_get_16SelectionPointer7m_label(SelectionPointer *self) {
  return new QString(self->m_label);
}

//  writes the data member QString SelectionPointer::m_label
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer7m_label(
    SelectionPointer *self,
    const QString *value) {
  self->m_label = *value;
}

//  reads the data member bool SelectionPointer::m_cachedIsSlicingActivated
extern "C" Q_DECL_EXPORT
bool ritual_get_16SelectionPointer26m_cachedIsSlicingActivated(
    SelectionPointer *self) {
  return self->m_cachedIsSlicingActivated;
}

//  writes the data member bool SelectionPointer::m_cachedIsSlicingActivated
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer26m_cachedIsSlicingActivated(
    SelectionPointer *self,
    bool value) {
  self->m_cachedIsSlicingActivated = value;
}

//  reads the data member GLfloat SelectionPointer::m_autoScaleAdjustment
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_16SelectionPointer21m_autoScaleAdjustment(
    SelectionPointer *self) {
  return self->m_autoScaleAdjustment;
}

//  writes the data member GLfloat SelectionPointer::m_autoScaleAdjustment
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer21m_autoScaleAdjustment(
    SelectionPointer *self,
    GLfloat value) {
  self->m_autoScaleAdjustment = value;
}

//  reads the data member QVector4D SelectionPointer::m_highlightColor
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_16SelectionPointer16m_highlightColor(
    SelectionPointer *self) {
  return &self->m_highlightColor;
}

//  writes the data member QVector4D SelectionPointer::m_highlightColor
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer16m_highlightColor(
    SelectionPointer *self,
    const QVector4D *value) {
  self->m_highlightColor = *value;
}

//  reads the data member QQuaternion SelectionPointer::m_rotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_16SelectionPointer10m_rotation(
    SelectionPointer *self) {
  return &self->m_rotation;
}

//  writes the data member QQuaternion SelectionPointer::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_16SelectionPointer10m_rotation(
    SelectionPointer *self,
    const QQuaternion *value) {
  self->m_rotation = *value;
}
