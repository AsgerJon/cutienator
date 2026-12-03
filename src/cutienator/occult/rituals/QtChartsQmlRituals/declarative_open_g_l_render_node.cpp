//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeopenglrendernode_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeopenglrendernode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtGui/qevent.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/private/declarativeopenglrendernode_p.h>
#include <QtGui/QOpenGLContext>
#include <QtGui/QOpenGLFunctions>
#include <QtOpenGL/QOpenGLFramebufferObjectFormat>
#include <QtOpenGL/QOpenGLFramebufferObject>
#include <QOpenGLShaderProgram>
#include <QtOpenGL/QOpenGLBuffer>
#include <QtQuick/QQuickOpenGLUtils>
#ifdef QDEBUG_TRACE_GL_FPS
#  include <QtCore/QElapsedTimer>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 68, as local:declarativeopenglrendernode.cpp:vertexSourceCore
static const char *vertexSourceCore =
        "#version 150\n"
        "in vec2 points;\n"
        "uniform vec2 min;\n"
        "uniform vec2 delta;\n"
        "uniform float pointSize;\n"
        "uniform mat4 matrix;\n"
        "void main() {\n"
        "  vec2 normalPoint = vec2(-1, -1) + ((points - min) / delta);\n"
        "  gl_Position = matrix * vec4(normalPoint, 0, 1);\n"
        "  gl_PointSize = pointSize;\n"
        "}";

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 80, as local:declarativeopenglrendernode.cpp:fragmentSourceCore
static const char *fragmentSourceCore =
        "#version 150\n"
        "uniform vec3 color;\n"
        "out vec4 fragColor;\n"
        "void main() {\n"
        "  fragColor = vec4(color,1);\n"
        "}\n";

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 88, as local:declarativeopenglrendernode.cpp:vertexSource
static const char *vertexSource =
        "attribute highp vec2 points;\n"
        "uniform highp vec2 min;\n"
        "uniform highp vec2 delta;\n"
        "uniform highp float pointSize;\n"
        "uniform highp mat4 matrix;\n"
        "void main() {\n"
        "  vec2 normalPoint = vec2(-1, -1) + ((points - min) / delta);\n"
        "  gl_Position = matrix * vec4(normalPoint, 0, 1);\n"
        "  gl_PointSize = pointSize;\n"
        "}";

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 99, as local:declarativeopenglrendernode.cpp:fragmentSource
static const char *fragmentSource =
        "uniform highp vec3 color;\n"
        "void main() {\n"
        "  gl_FragColor = vec4(color,1);\n"
        "}\n";

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 189, as _ZN27DeclarativeOpenGLRenderNode14setTextureSizeERK5QSize
inline void DeclarativeOpenGLRenderNode::setTextureSize(const QSize &size)
{
    m_textureSize = size;
    m_recreateFbo = true;
    m_renderNeeded = true;
    m_selectionRenderNeeded = true;
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 241, as _ZN27DeclarativeOpenGLRenderNode7setRectERK6QRectF
inline void DeclarativeOpenGLRenderNode::setRect(const QRectF &rect)
{
    m_rect = rect;

    if (m_imageNode)
        m_imageNode->setRect(rect);
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 249, as _ZN27DeclarativeOpenGLRenderNode15setAntialiasingEb
inline void DeclarativeOpenGLRenderNode::setAntialiasing(bool enable)
{
    if (m_antialiasing != enable) {
        m_antialiasing = enable;
        m_recreateFbo = true;
        m_renderNeeded = true;
    }
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 55, as _ZN27DeclarativeOpenGLRenderNodeD1Ev
inline DeclarativeOpenGLRenderNode::~DeclarativeOpenGLRenderNode()
{
    cleanXYSeriesResources(0);

    delete m_texture;
    delete m_fbo;
    delete m_resolvedFbo;
    delete m_selectionFbo;
    delete m_program;

    qDeleteAll(m_mouseEvents);
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 106, as _ZN27DeclarativeOpenGLRenderNode6initGLEv
inline void DeclarativeOpenGLRenderNode::initGL()
{
    recreateFBO();

    m_program = new QOpenGLShaderProgram;
    if (QOpenGLContext::currentContext()->format().profile() == QSurfaceFormat::CoreProfile) {
        m_program->addShaderFromSourceCode(QOpenGLShader::Vertex, vertexSourceCore);
        m_program->addShaderFromSourceCode(QOpenGLShader::Fragment, fragmentSourceCore);
    } else {
        m_program->addShaderFromSourceCode(QOpenGLShader::Vertex, vertexSource);
        m_program->addShaderFromSourceCode(QOpenGLShader::Fragment, fragmentSource);
    }
    m_program->bindAttributeLocation("points", 0);
    m_program->link();

    m_program->bind();
    m_colorUniformLoc = m_program->uniformLocation("color");
    m_minUniformLoc = m_program->uniformLocation("min");
    m_deltaUniformLoc = m_program->uniformLocation("delta");
    m_pointSizeUniformLoc = m_program->uniformLocation("pointSize");
    m_matrixUniformLoc = m_program->uniformLocation("matrix");

    // Create a vertex array object. In OpenGL ES 2.0 and OpenGL 2.x
    // implementations this is optional and support may not be present
    // at all. Nonetheless the below code works in all cases and makes
    // sure there is a VAO when one is needed.
    m_vao.create();
    QOpenGLVertexArrayObject::Binder vaoBinder(&m_vao);

#if !QT_CONFIG(opengles2)
    if (!QOpenGLContext::currentContext()->isOpenGLES()) {
        // Make it possible to change point primitive size and use textures with them in
        // the shaders. These are implicitly enabled in ES2.
        // Qt Quick doesn't change these flags, so it should be safe to just enable them
        // at initialization.
        glEnable(GL_PROGRAM_POINT_SIZE);
    }
#endif

    m_program->release();
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 272, as _ZN27DeclarativeOpenGLRenderNode8renderGLEb
inline void DeclarativeOpenGLRenderNode::renderGL(bool selection)
{
    glClearColor(0, 0, 0, 0);

    QOpenGLVertexArrayObject::Binder vaoBinder(&m_vao);
    m_program->bind();

    glClear(GL_COLOR_BUFFER_BIT);
    glEnableVertexAttribArray(0);

    glViewport(0, 0, m_textureSize.width(), m_textureSize.height());

    int counter = 0;
    for (auto i = m_xyDataMap.begin(), end = m_xyDataMap.end(); i != end; ++i) {
        QOpenGLBuffer *vbo = m_seriesBufferMap.value(i.key());
        GLXYSeriesData *data = i.value();

        if (data->visible) {
            if (selection) {
                m_selectionList[counter] = i.key();
                m_program->setUniformValue(m_colorUniformLoc, QVector3D((counter & 0xff) / 255.0f,
                                                                        ((counter & 0xff00) >> 8) / 255.0f,
                                                                        ((counter & 0xff0000) >> 16) / 255.0f));
                counter++;
            } else {
                m_program->setUniformValue(m_colorUniformLoc, data->color);
            }
            m_program->setUniformValue(m_minUniformLoc, data->min);
            m_program->setUniformValue(m_deltaUniformLoc, data->delta);
            m_program->setUniformValue(m_matrixUniformLoc, data->matrix);

            if (!vbo) {
                vbo = new QOpenGLBuffer;
                m_seriesBufferMap.insert(i.key(), vbo);
                vbo->create();
            }
            vbo->bind();
            if (data->dirty) {
                vbo->allocate(data->array.constData(), int(data->array.size() * sizeof(GLfloat)));
                data->dirty = false;
            }

            glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, 0, 0);
            if (data->type == QAbstractSeries::SeriesTypeLine) {
                glLineWidth(data->width);
                glDrawArrays(GL_LINE_STRIP, 0, data->array.size() / 2);
            } else { // Scatter
                m_program->setUniformValue(m_pointSizeUniformLoc, data->width);
                glDrawArrays(GL_POINTS, 0, data->array.size() / 2);
            }
            vbo->release();
        }
    }
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 327, as _ZN27DeclarativeOpenGLRenderNode15renderSelectionEv
inline void DeclarativeOpenGLRenderNode::renderSelection()
{
    m_selectionFbo->bind();

    m_selectionList.resize(m_xyDataMap.size());

    renderGL(true);

    m_selectionRenderNeeded = false;
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 338, as _ZN27DeclarativeOpenGLRenderNode12renderVisualEv
inline void DeclarativeOpenGLRenderNode::renderVisual()
{
    m_fbo->bind();

    renderGL(false);

    if (m_resolvedFbo) {
        QRect rect(QPoint(0, 0), m_fbo->size());
        QOpenGLFramebufferObject::blitFramebuffer(m_resolvedFbo, rect, m_fbo, rect);
    }

    markDirty(DirtyMaterial);

#ifdef QDEBUG_TRACE_GL_FPS
    static QElapsedTimer stopWatch;
    static int frameCount = -1;
    if (frameCount == -1) {
        stopWatch.start();
        frameCount = 0;
    }
    frameCount++;
    int elapsed = stopWatch.elapsed();
    if (elapsed >= 1000) {
        elapsed = stopWatch.restart();
        qreal fps = qreal(0.1 * int(10000.0 * (qreal(frameCount) / qreal(elapsed))));
        qDebug() << "FPS:" << fps;
        frameCount = 0;
    }
#endif
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 148, as _ZN27DeclarativeOpenGLRenderNode11recreateFBOEv
inline void DeclarativeOpenGLRenderNode::recreateFBO()
{
    QOpenGLFramebufferObjectFormat fboFormat;
    fboFormat.setAttachment(QOpenGLFramebufferObject::NoAttachment);

    int samples = 0;
    QOpenGLContext *context = QOpenGLContext::currentContext();

    if (m_antialiasing && (!context->isOpenGLES() || context->format().majorVersion() >= 3))
        samples = 4;
    fboFormat.setSamples(samples);

    delete m_fbo;
    delete m_resolvedFbo;
    delete m_selectionFbo;
    m_resolvedFbo = nullptr;

    m_fbo = new QOpenGLFramebufferObject(m_textureSize, fboFormat);
    if (samples > 0)
        m_resolvedFbo = new QOpenGLFramebufferObject(m_textureSize);
    m_selectionFbo = new QOpenGLFramebufferObject(m_textureSize);

    delete m_texture;
    uint textureId = m_resolvedFbo ? m_resolvedFbo->texture() : m_fbo->texture();
    m_texture = QNativeInterface::QSGOpenGLTexture::fromNative(textureId, m_window, m_textureSize, m_textureOptions);

    if (!m_imageNode) {
        m_imageNode = m_window->createImageNode();
        m_imageNode->setFiltering(QSGTexture::Linear);
        m_imageNode->setTextureCoordinatesTransform(QSGImageNode::MirrorVertically);
        m_imageNode->setFlag(OwnedByParent);
        if (!m_rect.isEmpty())
            m_imageNode->setRect(m_rect);
        appendChildNode(m_imageNode);
    }
    m_imageNode->setTexture(m_texture);

    m_recreateFbo = false;
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 397, as _ZN27DeclarativeOpenGLRenderNode22cleanXYSeriesResourcesEPK9QXYSeries
inline void DeclarativeOpenGLRenderNode::cleanXYSeriesResources(const QXYSeries *series)
{
    if (series) {
        delete m_seriesBufferMap.take(series);
        delete m_xyDataMap.take(series);
    } else {
        for (QOpenGLBuffer *buffer : std::as_const(m_seriesBufferMap))
            delete buffer;
        m_seriesBufferMap.clear();
        for (GLXYSeriesData *data : std::as_const(m_xyDataMap))
            delete data;
        m_xyDataMap.clear();
    }
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 412, as _ZN27DeclarativeOpenGLRenderNode17handleMouseEventsEv
inline void DeclarativeOpenGLRenderNode::handleMouseEvents()
{
    if (m_mouseEvents.size()) {
        if (m_xyDataMap.size()) {
            if (m_selectionRenderNeeded)
                renderSelection();
        }
        for (const QMouseEvent *event : std::as_const(m_mouseEvents)) {
            const QXYSeries *series = findSeriesAtEvent(event);
            switch (event->type()) {
            case QEvent::MouseMove: {
                if (series != m_lastHoverSeries) {
                    if (m_lastHoverSeries) {
                        m_mouseEventResponses.append(
                                    MouseEventResponse(MouseEventResponse::HoverLeave,
                                                       event->pos(), m_lastHoverSeries));
                    }
                    if (series) {
                        m_mouseEventResponses.append(
                                    MouseEventResponse(MouseEventResponse::HoverEnter,
                                                       event->pos(), series));
                    }
                    m_lastHoverSeries = series;
                }
                break;
            }
            case QEvent::MouseButtonPress: {
                if (series) {
                    m_mousePressed = true;
                    m_mousePressPos = event->pos();
                    m_lastPressSeries = series;
                    m_mouseEventResponses.append(
                                MouseEventResponse(MouseEventResponse::Pressed,
                                                   event->pos(), series));
                }
                break;
            }
            case QEvent::MouseButtonRelease: {
                m_mouseEventResponses.append(
                            MouseEventResponse(MouseEventResponse::Released,
                                               m_mousePressPos, m_lastPressSeries));
                if (m_mousePressed) {
                    m_mouseEventResponses.append(
                                MouseEventResponse(MouseEventResponse::Clicked,
                                                   m_mousePressPos, m_lastPressSeries));
                }
                if (m_lastHoverSeries == m_lastPressSeries && m_lastHoverSeries != series) {
                    if (m_lastHoverSeries) {
                        m_mouseEventResponses.append(
                                    MouseEventResponse(MouseEventResponse::HoverLeave,
                                                       event->pos(), m_lastHoverSeries));
                    }
                    m_lastHoverSeries = nullptr;
                }
                m_lastPressSeries = nullptr;
                m_mousePressed = false;
                break;
            }
            case QEvent::MouseButtonDblClick: {
                if (series) {
                    m_mouseEventResponses.append(
                                MouseEventResponse(MouseEventResponse::DoubleClicked,
                                                   event->pos(), series));
                }
                break;
            }
            default:
                break;
            }
        }

        qDeleteAll(m_mouseEvents);
        m_mouseEvents.clear();
    }
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 488, as _ZN27DeclarativeOpenGLRenderNode17findSeriesAtEventEPK11QMouseEvent
inline const QXYSeries *DeclarativeOpenGLRenderNode::findSeriesAtEvent(const QMouseEvent *event)
{
    const QXYSeries *series = nullptr;
    int index = -1;

    if (m_xyDataMap.size()) {
        m_selectionFbo->bind();

        GLubyte pixel[4] = {0, 0, 0, 0};
        glReadPixels(event->pos().x(), m_textureSize.height() - event->pos().y(),
                     1, 1, GL_RGBA, GL_UNSIGNED_BYTE,
                     (void *)pixel);
        if (pixel[3] == 0xff)
            index = pixel[0] + (pixel[1] << 8) + (pixel[2] << 16);
    }

    if (index >= 0 && index < m_selectionList.size())
        series = m_selectionList.at(index);

    return series;
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 198, as _ZN27DeclarativeOpenGLRenderNode13setSeriesDataEbRK5QHashIPK9QXYSeriesP14GLXYSeriesDataE
inline void DeclarativeOpenGLRenderNode::setSeriesData(bool mapDirty, const GLXYDataMap &dataMap)
{
    bool dirty = false;
    if (mapDirty) {
        // Series have changed, recreate map, but utilize old data where feasible
        GLXYDataMap oldMap = m_xyDataMap;
        m_xyDataMap.clear();

        for (auto i = dataMap.begin(), end = dataMap.end(); i != end; ++i) {
            GLXYSeriesData *data = oldMap.take(i.key());
            const GLXYSeriesData *newData = i.value();
            if (!data || newData->dirty) {
                if (!data)
                    data = new GLXYSeriesData;
                *data = *newData;
            }
            m_xyDataMap.insert(i.key(), data);
        }
        // Delete remaining old data
        for (auto i = oldMap.begin(), end = oldMap.end(); i != end; ++i) {
            delete i.value();
            cleanXYSeriesResources(i.key());
        }
        dirty = true;
    } else {
        // Series have not changed, so just copy dirty data over
        for (auto i = dataMap.begin(), end = dataMap.end(); i != end; ++i) {
            const GLXYSeriesData *newData = i.value();
            if (i.value()->dirty) {
                dirty = true;
                GLXYSeriesData *data = m_xyDataMap.value(i.key());
                if (data)
                    *data = *newData;
            }
        }
    }
    if (dirty) {
        markDirty(DirtyMaterial);
        m_renderNeeded = true;
        m_selectionRenderNeeded = true;
    }
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 266, as _ZN27DeclarativeOpenGLRenderNode23takeMouseEventResponsesER5QListI18MouseEventResponseE
inline void DeclarativeOpenGLRenderNode::takeMouseEventResponses(QList<MouseEventResponse> &responses)
{
    responses.append(m_mouseEventResponses);
    m_mouseEventResponses.clear();
}

//  from ../qtcharts/src/chartsqml2/declarativeopenglrendernode.cpp, line 258, as _ZN27DeclarativeOpenGLRenderNode14addMouseEventsERK5QListIP11QMouseEventE
inline void DeclarativeOpenGLRenderNode::addMouseEvents(const QList<QMouseEvent *> &events)
{
    if (events.size()) {
        m_mouseEvents.append(events);
        markDirty(DirtyMaterial);
    }
}
//  -----------------------------------------------------------------------

//  A DeclarativeOpenGLRenderNode that Python can take functions over in. Every DeclarativeOpenGLRenderNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QSize * (*CuteDeclarativeOpenGLRenderNodeCall0)(const void *, int *);
typedef void (*CuteDeclarativeOpenGLRenderNodeCall1)(const void *, const QSize *, int *);
typedef void (*CuteDeclarativeOpenGLRenderNodeCall2)(const void *, bool, const GLXYDataMap *, int *);
typedef void (*CuteDeclarativeOpenGLRenderNodeCall3)(const void *, const QRectF *, int *);
typedef void (*CuteDeclarativeOpenGLRenderNodeCall4)(const void *, bool, int *);
typedef void (*CuteDeclarativeOpenGLRenderNodeCall5)(const void *, const QList<QMouseEvent *> *, int *);
typedef void (*CuteDeclarativeOpenGLRenderNodeCall6)(const void *, QList<MouseEventResponse> *, int *);
typedef bool (*CuteDeclarativeOpenGLRenderNodeCall7)(const void *, int *);
typedef void (*CuteDeclarativeOpenGLRenderNodeCall8)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteDeclarativeOpenGLRenderNodeCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteDeclarativeOpenGLRenderNodeCall10)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeOpenGLRenderNodeCall11)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeOpenGLRenderNodeCall12)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeOpenGLRenderNodeCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeOpenGLRenderNodeCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeOpenGLRenderNodeCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteDeclarativeOpenGLRenderNode : public DeclarativeOpenGLRenderNode {
public:
  using DeclarativeOpenGLRenderNode::DeclarativeOpenGLRenderNode;
  void *taken[16] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK29DeclarativeAbstractRenderNode11textureSizeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode14setTextureSizeERK5QSize")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode13setSeriesDataEbRK5QHashIPK9QXYSeriesP14GLXYSeriesDataE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode7setRectERK6QRectF")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode15setAntialiasingEb")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode14addMouseEventsERK5QListIP11QMouseEventE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode23takeMouseEventResponsesER5QListI18MouseEventResponseE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QSGNode16isSubtreeBlockedEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QSGNode10preprocessEv")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSize DeclarativeOpenGLRenderNode::textureSize() const
  QSize textureSize() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall0 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return DeclarativeOpenGLRenderNode::textureSize();
  }

  //  void DeclarativeOpenGLRenderNode::setTextureSize(const QSize &size)
  void setTextureSize(const QSize &size) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall1 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall1>(taken[1]);
      cuteCall(this, &size, &cuteHandled);
      if (cuteHandled) return;
    }
    DeclarativeOpenGLRenderNode::setTextureSize(size);
  }

  //  void DeclarativeOpenGLRenderNode::setSeriesData(bool mapDirty, const
  //      GLXYDataMap &dataMap)
  void setSeriesData(bool mapDirty, const GLXYDataMap &dataMap) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall2 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall2>(taken[2]);
      cuteCall(this, mapDirty, &dataMap, &cuteHandled);
      if (cuteHandled) return;
    }
    DeclarativeOpenGLRenderNode::setSeriesData(mapDirty, dataMap);
  }

  //  void DeclarativeOpenGLRenderNode::setRect(const QRectF &rect)
  void setRect(const QRectF &rect) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall3 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall3>(taken[3]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    DeclarativeOpenGLRenderNode::setRect(rect);
  }

  //  void DeclarativeOpenGLRenderNode::setAntialiasing(bool enable)
  void setAntialiasing(bool enable) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall4 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall4>(taken[4]);
      cuteCall(this, enable, &cuteHandled);
      if (cuteHandled) return;
    }
    DeclarativeOpenGLRenderNode::setAntialiasing(enable);
  }

  //  void DeclarativeOpenGLRenderNode::addMouseEvents(const
  //      QList<QMouseEvent *> &events)
  void addMouseEvents(const QList<QMouseEvent *> &events) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall5 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall5>(taken[5]);
      cuteCall(this, &events, &cuteHandled);
      if (cuteHandled) return;
    }
    DeclarativeOpenGLRenderNode::addMouseEvents(events);
  }

  //  void DeclarativeOpenGLRenderNode::takeMouseEventResponses(QList<Mouse
  //      EventResponse> &responses)
  void takeMouseEventResponses(
      QList<MouseEventResponse> &responses) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall6 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall6>(taken[6]);
      cuteCall(this, &responses, &cuteHandled);
      if (cuteHandled) return;
    }
    DeclarativeOpenGLRenderNode::takeMouseEventResponses(responses);
  }

  //  bool QSGNode::isSubtreeBlocked() const
  bool isSubtreeBlocked() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall7 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall8 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGNode::preprocess();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall9 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall10 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall11 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall12 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall13 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall14 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall14>(taken[14]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteDeclarativeOpenGLRenderNodeCall15 cuteCall = reinterpret_cast<CuteDeclarativeOpenGLRenderNodeCall15>(taken[15]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : DeclarativeOpenGLRenderNode::metaObject();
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
    return DeclarativeOpenGLRenderNode::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *DeclarativeOpenGLRenderNode::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27DeclarativeOpenGLRenderNode10metaObjectEv(
    const DeclarativeOpenGLRenderNode *self) {
  return self->metaObject();
}

//  void *DeclarativeOpenGLRenderNode::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27DeclarativeOpenGLRenderNode11qt_metacastEPKc(
    DeclarativeOpenGLRenderNode *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int DeclarativeOpenGLRenderNode::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27DeclarativeOpenGLRenderNode11qt_metacallEN11QMetaObject4CallEiPPv(
    DeclarativeOpenGLRenderNode *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  DeclarativeOpenGLRenderNode::~DeclarativeOpenGLRenderNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNodeD1Ev(
    DeclarativeOpenGLRenderNode *self) {
  delete self;
}

//  void DeclarativeOpenGLRenderNode::initGL()
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode6initGLEv(
    DeclarativeOpenGLRenderNode *self) {
  self->initGL();
}

//  QSize DeclarativeOpenGLRenderNode::textureSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK27DeclarativeOpenGLRenderNode11textureSizeEv(
    const DeclarativeOpenGLRenderNode *self) {
  return new QSize(self->textureSize());
}

//  void DeclarativeOpenGLRenderNode::setTextureSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode14setTextureSizeERK5QSize(
    DeclarativeOpenGLRenderNode *self,
    const QSize *size) {
  self->setTextureSize(*size);
}

//  void DeclarativeOpenGLRenderNode::setSeriesData(bool mapDirty, const
//      GLXYDataMap &dataMap)
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode13setSeriesDataEbRK5QHashIPK9QXYSeriesP14GLXYSeriesDataE(
    DeclarativeOpenGLRenderNode *self,
    bool mapDirty,
    const GLXYDataMap *dataMap) {
  self->setSeriesData(mapDirty, *dataMap);
}

//  void DeclarativeOpenGLRenderNode::setRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode7setRectERK6QRectF(
    DeclarativeOpenGLRenderNode *self,
    const QRectF *rect) {
  self->setRect(*rect);
}

//  void DeclarativeOpenGLRenderNode::setAntialiasing(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode15setAntialiasingEb(
    DeclarativeOpenGLRenderNode *self,
    bool enable) {
  self->setAntialiasing(enable);
}

//  void DeclarativeOpenGLRenderNode::addMouseEvents(const QList<QMouseEvent
//      *> &events)
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode14addMouseEventsERK5QListIP11QMouseEventE(
    DeclarativeOpenGLRenderNode *self,
    const QList<QMouseEvent *> *events) {
  self->addMouseEvents(*events);
}

//  void DeclarativeOpenGLRenderNode::takeMouseEventResponses(QList<MouseEven
//      tResponse> &responses)
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode23takeMouseEventResponsesER5QListI18MouseEventResponseE(
    DeclarativeOpenGLRenderNode *self,
    QList<MouseEventResponse> *responses) {
  self->takeMouseEventResponses(*responses);
}

//  void DeclarativeOpenGLRenderNode::render()
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode6renderEv(
    DeclarativeOpenGLRenderNode *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeOpenGLRenderNode")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "render()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "render()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeOpenGLRenderNode::renderGL(bool selection)
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode8renderGLEb(
    DeclarativeOpenGLRenderNode *self,
    bool selection) {
  self->renderGL(selection);
}

//  void DeclarativeOpenGLRenderNode::renderSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode15renderSelectionEv(
    DeclarativeOpenGLRenderNode *self) {
  self->renderSelection();
}

//  void DeclarativeOpenGLRenderNode::renderVisual()
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode12renderVisualEv(
    DeclarativeOpenGLRenderNode *self) {
  self->renderVisual();
}

//  void DeclarativeOpenGLRenderNode::recreateFBO()
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode11recreateFBOEv(
    DeclarativeOpenGLRenderNode *self) {
  self->recreateFBO();
}

//  void DeclarativeOpenGLRenderNode::cleanXYSeriesResources(const QXYSeries
//      *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode22cleanXYSeriesResourcesEPK9QXYSeries(
    DeclarativeOpenGLRenderNode *self,
    const QXYSeries *series) {
  self->cleanXYSeriesResources(series);
}

//  void DeclarativeOpenGLRenderNode::handleMouseEvents()
extern "C" Q_DECL_EXPORT
void ritual_ZN27DeclarativeOpenGLRenderNode17handleMouseEventsEv(
    DeclarativeOpenGLRenderNode *self) {
  self->handleMouseEvents();
}

//  const QXYSeries *DeclarativeOpenGLRenderNode::findSeriesAtEvent(const
//      QMouseEvent *event)
extern "C" Q_DECL_EXPORT
const QXYSeries *ritual_ZN27DeclarativeOpenGLRenderNode17findSeriesAtEventEPK11QMouseEvent(
    DeclarativeOpenGLRenderNode *self,
    const QMouseEvent *event) {
  return self->findSeriesAtEvent(event);
}

//  DeclarativeOpenGLRenderNode as the DeclarativeAbstractRenderNode it is
//      built on
extern "C" Q_DECL_EXPORT
DeclarativeAbstractRenderNode *ritual_cast_DeclarativeOpenGLRenderNode_DeclarativeAbstractRenderNode(
    DeclarativeOpenGLRenderNode *self) {
  return static_cast<DeclarativeAbstractRenderNode *>(self);
}

//  DeclarativeOpenGLRenderNode as the QOpenGLFunctions it is built on
extern "C" Q_DECL_EXPORT
QOpenGLFunctions *ritual_cast_DeclarativeOpenGLRenderNode_QOpenGLFunctions(
    DeclarativeOpenGLRenderNode *self) {
  return static_cast<QOpenGLFunctions *>(self);
}

//  a Python function taken by a CuteDeclarativeOpenGLRenderNode, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DeclarativeOpenGLRenderNode(
    DeclarativeOpenGLRenderNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteDeclarativeOpenGLRenderNode *>(self)->take(key, call);
}

//  the method list moc wrote for DeclarativeOpenGLRenderNode, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_DeclarativeOpenGLRenderNode() {
  return &DeclarativeOpenGLRenderNode::staticMetaObject;
}

//  QSize DeclarativeOpenGLRenderNode::textureSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK27DeclarativeOpenGLRenderNode11textureSizeEv(
    const DeclarativeOpenGLRenderNode *self) {
  return new QSize(self->DeclarativeOpenGLRenderNode::textureSize());
}

//  void DeclarativeOpenGLRenderNode::setTextureSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27DeclarativeOpenGLRenderNode14setTextureSizeERK5QSize(
    DeclarativeOpenGLRenderNode *self,
    const QSize *size) {
  self->DeclarativeOpenGLRenderNode::setTextureSize(*size);
}

//  void DeclarativeOpenGLRenderNode::setRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27DeclarativeOpenGLRenderNode7setRectERK6QRectF(
    DeclarativeOpenGLRenderNode *self,
    const QRectF *rect) {
  self->DeclarativeOpenGLRenderNode::setRect(*rect);
}

//  void DeclarativeOpenGLRenderNode::setAntialiasing(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27DeclarativeOpenGLRenderNode15setAntialiasingEb(
    DeclarativeOpenGLRenderNode *self,
    bool enable) {
  self->DeclarativeOpenGLRenderNode::setAntialiasing(enable);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeabstractrendernode_p.h>
#include <QtCore/qpoint.h>

//  reads the data member QSGTexture * DeclarativeOpenGLRenderNode::m_texture
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_get_27DeclarativeOpenGLRenderNode9m_texture(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_texture;
}

//  writes the data member QSGTexture *
//      DeclarativeOpenGLRenderNode::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode9m_texture(
    DeclarativeOpenGLRenderNode *self,
    QSGTexture *value) {
  self->m_texture = value;
}

//  reads the data member QSGImageNode *
//      DeclarativeOpenGLRenderNode::m_imageNode
extern "C" Q_DECL_EXPORT
QSGImageNode *ritual_get_27DeclarativeOpenGLRenderNode11m_imageNode(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_imageNode;
}

//  writes the data member QSGImageNode *
//      DeclarativeOpenGLRenderNode::m_imageNode
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode11m_imageNode(
    DeclarativeOpenGLRenderNode *self,
    QSGImageNode *value) {
  self->m_imageNode = value;
}

//  reads the data member QQuickWindow *
//      DeclarativeOpenGLRenderNode::m_window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_27DeclarativeOpenGLRenderNode8m_window(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_window;
}

//  writes the data member QQuickWindow *
//      DeclarativeOpenGLRenderNode::m_window
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode8m_window(
    DeclarativeOpenGLRenderNode *self,
    QQuickWindow *value) {
  self->m_window = value;
}

//  reads the data member QQuickWindow::CreateTextureOptions
//      DeclarativeOpenGLRenderNode::m_textureOptions
extern "C" Q_DECL_EXPORT
int ritual_get_27DeclarativeOpenGLRenderNode16m_textureOptions(
    DeclarativeOpenGLRenderNode *self) {
  return static_cast<int>(self->m_textureOptions.toInt());
}

//  writes the data member QQuickWindow::CreateTextureOptions
//      DeclarativeOpenGLRenderNode::m_textureOptions
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode16m_textureOptions(
    DeclarativeOpenGLRenderNode *self,
    int value) {
  self->m_textureOptions = QFlags<QQuickWindow::CreateTextureOption>::fromInt(value);
}

//  reads the data member QSize DeclarativeOpenGLRenderNode::m_textureSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_27DeclarativeOpenGLRenderNode13m_textureSize(
    DeclarativeOpenGLRenderNode *self) {
  return &self->m_textureSize;
}

//  writes the data member QSize DeclarativeOpenGLRenderNode::m_textureSize
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode13m_textureSize(
    DeclarativeOpenGLRenderNode *self,
    const QSize *value) {
  self->m_textureSize = *value;
}

//  reads the data member bool DeclarativeOpenGLRenderNode::m_recreateFbo
extern "C" Q_DECL_EXPORT
bool ritual_get_27DeclarativeOpenGLRenderNode13m_recreateFbo(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_recreateFbo;
}

//  writes the data member bool DeclarativeOpenGLRenderNode::m_recreateFbo
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode13m_recreateFbo(
    DeclarativeOpenGLRenderNode *self,
    bool value) {
  self->m_recreateFbo = value;
}

//  reads the data member QOpenGLFramebufferObject *
//      DeclarativeOpenGLRenderNode::m_fbo
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObject *ritual_get_27DeclarativeOpenGLRenderNode5m_fbo(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_fbo;
}

//  writes the data member QOpenGLFramebufferObject *
//      DeclarativeOpenGLRenderNode::m_fbo
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode5m_fbo(
    DeclarativeOpenGLRenderNode *self,
    QOpenGLFramebufferObject *value) {
  self->m_fbo = value;
}

//  reads the data member QOpenGLFramebufferObject *
//      DeclarativeOpenGLRenderNode::m_resolvedFbo
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObject *ritual_get_27DeclarativeOpenGLRenderNode13m_resolvedFbo(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_resolvedFbo;
}

//  writes the data member QOpenGLFramebufferObject *
//      DeclarativeOpenGLRenderNode::m_resolvedFbo
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode13m_resolvedFbo(
    DeclarativeOpenGLRenderNode *self,
    QOpenGLFramebufferObject *value) {
  self->m_resolvedFbo = value;
}

//  reads the data member QOpenGLFramebufferObject *
//      DeclarativeOpenGLRenderNode::m_selectionFbo
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObject *ritual_get_27DeclarativeOpenGLRenderNode14m_selectionFbo(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_selectionFbo;
}

//  writes the data member QOpenGLFramebufferObject *
//      DeclarativeOpenGLRenderNode::m_selectionFbo
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode14m_selectionFbo(
    DeclarativeOpenGLRenderNode *self,
    QOpenGLFramebufferObject *value) {
  self->m_selectionFbo = value;
}

//  reads the data member QOpenGLShaderProgram *
//      DeclarativeOpenGLRenderNode::m_program
extern "C" Q_DECL_EXPORT
QOpenGLShaderProgram *ritual_get_27DeclarativeOpenGLRenderNode9m_program(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_program;
}

//  writes the data member QOpenGLShaderProgram *
//      DeclarativeOpenGLRenderNode::m_program
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode9m_program(
    DeclarativeOpenGLRenderNode *self,
    QOpenGLShaderProgram *value) {
  self->m_program = value;
}

//  reads the data member int DeclarativeOpenGLRenderNode::m_shaderAttribLoc
extern "C" Q_DECL_EXPORT
int ritual_get_27DeclarativeOpenGLRenderNode17m_shaderAttribLoc(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_shaderAttribLoc;
}

//  writes the data member int DeclarativeOpenGLRenderNode::m_shaderAttribLoc
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode17m_shaderAttribLoc(
    DeclarativeOpenGLRenderNode *self,
    int value) {
  self->m_shaderAttribLoc = value;
}

//  reads the data member int DeclarativeOpenGLRenderNode::m_colorUniformLoc
extern "C" Q_DECL_EXPORT
int ritual_get_27DeclarativeOpenGLRenderNode17m_colorUniformLoc(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_colorUniformLoc;
}

//  writes the data member int DeclarativeOpenGLRenderNode::m_colorUniformLoc
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode17m_colorUniformLoc(
    DeclarativeOpenGLRenderNode *self,
    int value) {
  self->m_colorUniformLoc = value;
}

//  reads the data member int DeclarativeOpenGLRenderNode::m_minUniformLoc
extern "C" Q_DECL_EXPORT
int ritual_get_27DeclarativeOpenGLRenderNode15m_minUniformLoc(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_minUniformLoc;
}

//  writes the data member int DeclarativeOpenGLRenderNode::m_minUniformLoc
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode15m_minUniformLoc(
    DeclarativeOpenGLRenderNode *self,
    int value) {
  self->m_minUniformLoc = value;
}

//  reads the data member int DeclarativeOpenGLRenderNode::m_deltaUniformLoc
extern "C" Q_DECL_EXPORT
int ritual_get_27DeclarativeOpenGLRenderNode17m_deltaUniformLoc(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_deltaUniformLoc;
}

//  writes the data member int DeclarativeOpenGLRenderNode::m_deltaUniformLoc
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode17m_deltaUniformLoc(
    DeclarativeOpenGLRenderNode *self,
    int value) {
  self->m_deltaUniformLoc = value;
}

//  reads the data member int
//      DeclarativeOpenGLRenderNode::m_pointSizeUniformLoc
extern "C" Q_DECL_EXPORT
int ritual_get_27DeclarativeOpenGLRenderNode21m_pointSizeUniformLoc(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_pointSizeUniformLoc;
}

//  writes the data member int
//      DeclarativeOpenGLRenderNode::m_pointSizeUniformLoc
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode21m_pointSizeUniformLoc(
    DeclarativeOpenGLRenderNode *self,
    int value) {
  self->m_pointSizeUniformLoc = value;
}

//  reads the data member int DeclarativeOpenGLRenderNode::m_matrixUniformLoc
extern "C" Q_DECL_EXPORT
int ritual_get_27DeclarativeOpenGLRenderNode18m_matrixUniformLoc(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_matrixUniformLoc;
}

//  writes the data member int
//      DeclarativeOpenGLRenderNode::m_matrixUniformLoc
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode18m_matrixUniformLoc(
    DeclarativeOpenGLRenderNode *self,
    int value) {
  self->m_matrixUniformLoc = value;
}

//  reads the data member bool DeclarativeOpenGLRenderNode::m_renderNeeded
extern "C" Q_DECL_EXPORT
bool ritual_get_27DeclarativeOpenGLRenderNode14m_renderNeeded(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_renderNeeded;
}

//  writes the data member bool DeclarativeOpenGLRenderNode::m_renderNeeded
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode14m_renderNeeded(
    DeclarativeOpenGLRenderNode *self,
    bool value) {
  self->m_renderNeeded = value;
}

//  reads the data member QRectF DeclarativeOpenGLRenderNode::m_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_27DeclarativeOpenGLRenderNode6m_rect(
    DeclarativeOpenGLRenderNode *self) {
  return &self->m_rect;
}

//  writes the data member QRectF DeclarativeOpenGLRenderNode::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode6m_rect(
    DeclarativeOpenGLRenderNode *self,
    const QRectF *value) {
  self->m_rect = *value;
}

//  reads the data member bool DeclarativeOpenGLRenderNode::m_antialiasing
extern "C" Q_DECL_EXPORT
bool ritual_get_27DeclarativeOpenGLRenderNode14m_antialiasing(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_antialiasing;
}

//  writes the data member bool DeclarativeOpenGLRenderNode::m_antialiasing
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode14m_antialiasing(
    DeclarativeOpenGLRenderNode *self,
    bool value) {
  self->m_antialiasing = value;
}

//  reads the data member QList<QMouseEvent *>
//      DeclarativeOpenGLRenderNode::m_mouseEvents
extern "C" Q_DECL_EXPORT
QList<QMouseEvent *> *ritual_get_27DeclarativeOpenGLRenderNode13m_mouseEvents(
    DeclarativeOpenGLRenderNode *self) {
  return &self->m_mouseEvents;
}

//  writes the data member QList<QMouseEvent *>
//      DeclarativeOpenGLRenderNode::m_mouseEvents
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode13m_mouseEvents(
    DeclarativeOpenGLRenderNode *self,
    const QList<QMouseEvent *> *value) {
  self->m_mouseEvents = *value;
}

//  reads the data member QList<MouseEventResponse>
//      DeclarativeOpenGLRenderNode::m_mouseEventResponses
extern "C" Q_DECL_EXPORT
QList<MouseEventResponse> *ritual_get_27DeclarativeOpenGLRenderNode21m_mouseEventResponses(
    DeclarativeOpenGLRenderNode *self) {
  return &self->m_mouseEventResponses;
}

//  writes the data member QList<MouseEventResponse>
//      DeclarativeOpenGLRenderNode::m_mouseEventResponses
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode21m_mouseEventResponses(
    DeclarativeOpenGLRenderNode *self,
    const QList<MouseEventResponse> *value) {
  self->m_mouseEventResponses = *value;
}

//  reads the data member bool
//      DeclarativeOpenGLRenderNode::m_selectionRenderNeeded
extern "C" Q_DECL_EXPORT
bool ritual_get_27DeclarativeOpenGLRenderNode23m_selectionRenderNeeded(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_selectionRenderNeeded;
}

//  writes the data member bool
//      DeclarativeOpenGLRenderNode::m_selectionRenderNeeded
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode23m_selectionRenderNeeded(
    DeclarativeOpenGLRenderNode *self,
    bool value) {
  self->m_selectionRenderNeeded = value;
}

//  reads the data member QPoint DeclarativeOpenGLRenderNode::m_mousePressPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_27DeclarativeOpenGLRenderNode15m_mousePressPos(
    DeclarativeOpenGLRenderNode *self) {
  return &self->m_mousePressPos;
}

//  writes the data member QPoint
//      DeclarativeOpenGLRenderNode::m_mousePressPos
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode15m_mousePressPos(
    DeclarativeOpenGLRenderNode *self,
    const QPoint *value) {
  self->m_mousePressPos = *value;
}

//  reads the data member bool DeclarativeOpenGLRenderNode::m_mousePressed
extern "C" Q_DECL_EXPORT
bool ritual_get_27DeclarativeOpenGLRenderNode14m_mousePressed(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_mousePressed;
}

//  writes the data member bool DeclarativeOpenGLRenderNode::m_mousePressed
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode14m_mousePressed(
    DeclarativeOpenGLRenderNode *self,
    bool value) {
  self->m_mousePressed = value;
}

//  reads the data member const QXYSeries *
//      DeclarativeOpenGLRenderNode::m_lastPressSeries
extern "C" Q_DECL_EXPORT
const QXYSeries *ritual_get_27DeclarativeOpenGLRenderNode17m_lastPressSeries(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_lastPressSeries;
}

//  writes the data member const QXYSeries *
//      DeclarativeOpenGLRenderNode::m_lastPressSeries
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode17m_lastPressSeries(
    DeclarativeOpenGLRenderNode *self,
    const QXYSeries *value) {
  self->m_lastPressSeries = value;
}

//  reads the data member const QXYSeries *
//      DeclarativeOpenGLRenderNode::m_lastHoverSeries
extern "C" Q_DECL_EXPORT
const QXYSeries *ritual_get_27DeclarativeOpenGLRenderNode17m_lastHoverSeries(
    DeclarativeOpenGLRenderNode *self) {
  return self->m_lastHoverSeries;
}

//  writes the data member const QXYSeries *
//      DeclarativeOpenGLRenderNode::m_lastHoverSeries
extern "C" Q_DECL_EXPORT
void ritual_set_27DeclarativeOpenGLRenderNode17m_lastHoverSeries(
    DeclarativeOpenGLRenderNode *self,
    const QXYSeries *value) {
  self->m_lastHoverSeries = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)

//  void DeclarativeOpenGLRenderNode::setSeriesData(bool mapDirty, const
//      GLXYDataMap &dataMap)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27DeclarativeOpenGLRenderNode13setSeriesDataEbRK5QHashIPK9QXYSeriesP14GLXYSeriesDataE(
    DeclarativeOpenGLRenderNode *self,
    bool mapDirty,
    const GLXYDataMap *dataMap) {
  self->DeclarativeOpenGLRenderNode::setSeriesData(mapDirty, *dataMap);
}

//  void DeclarativeOpenGLRenderNode::takeMouseEventResponses(QList<MouseEven
//      tResponse> &responses)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27DeclarativeOpenGLRenderNode23takeMouseEventResponsesER5QListI18MouseEventResponseE(
    DeclarativeOpenGLRenderNode *self,
    QList<MouseEventResponse> *responses) {
  self->DeclarativeOpenGLRenderNode::takeMouseEventResponses(*responses);
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(opengl)

//  void DeclarativeOpenGLRenderNode::addMouseEvents(const QList<QMouseEvent
//      *> &events)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27DeclarativeOpenGLRenderNode14addMouseEventsERK5QListIP11QMouseEventE(
    DeclarativeOpenGLRenderNode *self,
    const QList<QMouseEvent *> *events) {
  self->DeclarativeOpenGLRenderNode::addMouseEvents(*events);
}

#endif  // QT_CONFIG(opengl)
