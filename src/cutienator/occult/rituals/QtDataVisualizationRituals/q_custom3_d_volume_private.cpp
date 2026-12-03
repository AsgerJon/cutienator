//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/qcustom3dvolume_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QCustom3DVolumePrivate'
//  is pasted in, cut from what the moc of Qt 6.12.0 writes for its header:
//  Qt's library keeps it to itself; added are 3 rituals that lean on what
//  moc writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/qcustom3dvolume_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qimage.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtDataVisualization/private/qcustom3dvolume_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtGui/qquaternion.h>
#include <QtDataVisualization/private/qcustom3ditem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtDataVisualization__QCustom3DVolumePrivate.cpp, line 1, as moc:QCustom3DVolumePrivate
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN22QCustom3DVolumePrivateE_t {};
} // unnamed namespace

template <> constexpr inline auto QCustom3DVolumePrivate::qt_create_metaobjectdata<qt_meta_tag_ZN22QCustom3DVolumePrivateE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QCustom3DVolumePrivate"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QCustom3DVolumePrivate, qt_meta_tag_ZN22QCustom3DVolumePrivateE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QCustom3DVolumePrivate::staticMetaObject = { {
    QMetaObject::SuperData::link<QCustom3DItemPrivate::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN22QCustom3DVolumePrivateE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN22QCustom3DVolumePrivateE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN22QCustom3DVolumePrivateE_t>.metaTypes,
    nullptr
} };

void QCustom3DVolumePrivate::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QCustom3DVolumePrivate *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QCustom3DVolumePrivate::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QCustom3DVolumePrivate::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN22QCustom3DVolumePrivateE_t>.strings))
        return static_cast<void*>(this);
    return QCustom3DItemPrivate::qt_metacast(_clname);
}

int QCustom3DVolumePrivate::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QCustom3DItemPrivate::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dvolume.cpp, line 1198, as _ZN22QCustom3DVolumePrivateD0Ev
inline QCustom3DVolumePrivate::~QCustom3DVolumePrivate()
{
    delete m_textureData;
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 460, as _ZN20QCustom3DItemPrivateC2EP13QCustom3DItem
inline QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItem *q) :
    q_ptr(q),
    m_textureImage(QImage(1, 1, QImage::Format_ARGB32)),
    m_position(QVector3D(0.0f, 0.0f, 0.0f)),
    m_positionAbsolute(false),
    m_scaling(QVector3D(0.1f, 0.1f, 0.1f)),
    m_scalingAbsolute(true),
    m_rotation(identityQuaternion),
    m_visible(true),
    m_shadowCasting(true),
    m_isLabelItem(false),
    m_isVolumeItem(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 493, as _ZN20QCustom3DItemPrivateD2Ev
inline QCustom3DItemPrivate::~QCustom3DItemPrivate()
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 475, as _ZN20QCustom3DItemPrivateC2EP13QCustom3DItemRK7QStringRK9QVector3DS7_RK11QQuaternion
inline QCustom3DItemPrivate::QCustom3DItemPrivate(QCustom3DItem *q, const QString &meshFile,
                                           const QVector3D &position, const QVector3D &scaling,
                                           const QQuaternion &rotation) :
    q_ptr(q),
    m_textureImage(QImage(1, 1, QImage::Format_ARGB32)),
    m_meshFile(meshFile),
    m_position(position),
    m_positionAbsolute(false),
    m_scaling(scaling),
    m_scalingAbsolute(true),
    m_rotation(rotation),
    m_visible(true),
    m_shadowCasting(true),
    m_isLabelItem(false),
    m_isVolumeItem(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 508, as _ZN20QCustom3DItemPrivate14resetDirtyBitsEv
inline void QCustom3DItemPrivate::resetDirtyBits()
{
    m_dirtyBits.textureDirty = false;
    m_dirtyBits.meshDirty = false;
    m_dirtyBits.positionDirty = false;
    m_dirtyBits.scalingDirty = false;
    m_dirtyBits.rotationDirty = false;
    m_dirtyBits.visibleDirty = false;
    m_dirtyBits.shadowCastingDirty = false;
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dvolume.cpp, line 1134, as _ZN22QCustom3DVolumePrivateC1EP15QCustom3DVolume
inline QCustom3DVolumePrivate::QCustom3DVolumePrivate(QCustom3DVolume *q) :
    QCustom3DItemPrivate(q),
    m_textureWidth(0),
    m_textureHeight(0),
    m_textureDepth(0),
    m_sliceIndexX(-1),
    m_sliceIndexY(-1),
    m_sliceIndexZ(-1),
    m_textureFormat(QImage::Format_ARGB32),
    m_textureData(0),
    m_alphaMultiplier(1.0f),
    m_preserveOpacity(true),
    m_useHighDefShader(true),
    m_drawSlices(false),
    m_drawSliceFrames(false),
    m_sliceFrameColor(Qt::black),
    m_sliceFrameWidths(QVector3D(0.01f, 0.01f, 0.01f)),
    m_sliceFrameGaps(QVector3D(0.01f, 0.01f, 0.01f)),
    m_sliceFrameThicknesses(QVector3D(0.01f, 0.01f, 0.01f))
{
    m_isVolumeItem = true;
    m_meshFile = QStringLiteral(":/defaultMeshes/barFull");
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dvolume.cpp, line 1158, as _ZN22QCustom3DVolumePrivateC1EP15QCustom3DVolumeRK9QVector3DS4_RK11QQuaternioniiiP5QListIhEN6QImage6FormatERKS8_IjE
inline QCustom3DVolumePrivate::QCustom3DVolumePrivate(
        QCustom3DVolume *q, const QVector3D &position, const QVector3D &scaling,
        const QQuaternion &rotation, int textureWidth, int textureHeight, int textureDepth,
        QList<uchar> *textureData, QImage::Format textureFormat, const QList<QRgb> &colorTable)
    : QCustom3DItemPrivate(q, QStringLiteral(":/defaultMeshes/barFull"), position, scaling,
                           rotation),
      m_textureWidth(textureWidth),
      m_textureHeight(textureHeight),
      m_textureDepth(textureDepth),
      m_sliceIndexX(-1),
      m_sliceIndexY(-1),
      m_sliceIndexZ(-1),
      m_textureFormat(textureFormat),
      m_colorTable(colorTable),
      m_textureData(textureData),
      m_alphaMultiplier(1.0f),
      m_preserveOpacity(true),
      m_useHighDefShader(true),
      m_drawSlices(false),
      m_drawSliceFrames(false),
      m_sliceFrameColor(Qt::black),
      m_sliceFrameWidths(QVector3D(0.01f, 0.01f, 0.01f)),
      m_sliceFrameGaps(QVector3D(0.01f, 0.01f, 0.01f)),
      m_sliceFrameThicknesses(QVector3D(0.01f, 0.01f, 0.01f))
{
    m_isVolumeItem = true;
    m_shadowCasting = false;

    if (m_textureWidth < 0)
        m_textureWidth = 0;
    if (m_textureHeight < 0)
        m_textureHeight = 0;
    if (m_textureDepth < 0)
        m_textureDepth = 0;

    if (m_textureFormat != QImage::Format_Indexed8)
        m_textureFormat = QImage::Format_ARGB32;

}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dvolume.cpp, line 1203, as _ZN22QCustom3DVolumePrivate14resetDirtyBitsEv
inline void QCustom3DVolumePrivate::resetDirtyBits()
{
    QCustom3DItemPrivate::resetDirtyBits();

    m_dirtyBitsVolume.textureDimensionsDirty = false;
    m_dirtyBitsVolume.slicesDirty = false;
    m_dirtyBitsVolume.colorTableDirty = false;
    m_dirtyBitsVolume.textureDataDirty = false;
    m_dirtyBitsVolume.textureFormatDirty = false;
    m_dirtyBitsVolume.alphaDirty = false;
    m_dirtyBitsVolume.shaderDirty = false;
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dvolume.cpp, line 1216, as _ZN22QCustom3DVolumePrivate11renderSliceEN2Qt4AxisEi
inline QImage QCustom3DVolumePrivate::renderSlice(Qt::Axis axis, int index)
{
    if (index < 0)
        return QImage();

    int x;
    int y;
    if (axis == Qt::XAxis) {
        if (index >= m_textureWidth)
            return QImage();
        x = m_textureDepth;
        y = m_textureHeight;
    } else if (axis == Qt::YAxis) {
        if (index >= m_textureHeight)
            return QImage();
        x = m_textureWidth;
        y = m_textureDepth;
    } else {
        if (index >= m_textureDepth)
            return QImage();
        x = m_textureWidth;
        y = m_textureHeight;
    }

    int padding = 0;
    int pixelWidth = 4;
    int dataWidth = qptr()->textureDataWidth();
    if (m_textureFormat == QImage::Format_Indexed8) {
        padding = x % 4;
        pixelWidth = 1;
    }
    QList<uchar> data((x + padding) * y * pixelWidth);
    int frameSize = qptr()->textureDataWidth() * m_textureHeight;

    int dataIndex = 0;
    if (axis == Qt::XAxis) {
        for (int i = 0; i < y; i++) {
            const uchar *p = m_textureData->constData()
                    + (index * pixelWidth) + (dataWidth * i);
            for (int j = 0; j < x; j++) {
                for (int k = 0; k < pixelWidth; k++)
                    data[dataIndex++] = *(p + k);
                p += frameSize;
            }
        }
    } else if (axis == Qt::YAxis) {
        for (int i = y - 1; i >= 0; i--) {
            const uchar *p = m_textureData->constData() + (index * dataWidth)
                    + (frameSize * i);
            for (int j = 0; j < (x * pixelWidth); j++) {
                data[dataIndex++] = *p;
                p++;
            }
        }
    } else {
        for (int i = 0; i < y; i++) {
            const uchar *p = m_textureData->constData() + (index * frameSize) + (dataWidth * i);
            for (int j = 0; j < (x * pixelWidth); j++) {
                data[dataIndex++] = *p;
                p++;
            }
        }
    }

    if (m_textureFormat != QImage::Format_Indexed8 && m_alphaMultiplier != 1.0f) {
        for (int i = pixelWidth - 1; i < data.size(); i += pixelWidth)
            data[i] = static_cast<uchar>(multipliedAlphaValue(data.at(i)));
    }

    return [&] {
    QImage image(data.constData(), x, y, x * pixelWidth, m_textureFormat);
    image.bits(); // Call bits() to detach the new image from local data
    if (m_textureFormat == QImage::Format_Indexed8) {
        QList<QRgb> colorTable = m_colorTable;
        if (m_alphaMultiplier != 1.0f) {
            for (int i = 0; i < colorTable.size(); i++) {
                QRgb curCol = colorTable.at(i);
                int alpha = multipliedAlphaValue(qAlpha(curCol));
                if (alpha != qAlpha(curCol))
                    colorTable[i] = qRgba(qRed(curCol), qGreen(curCol), qBlue(curCol), alpha);
            }
        }
        image.setColorTable(colorTable);
    }

    return image;
    }();
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dvolume.cpp, line 1315, as _ZN22QCustom3DVolumePrivate4qptrEv
inline QCustom3DVolume *QCustom3DVolumePrivate::qptr()
{
    return static_cast<QCustom3DVolume *>(q_ptr);
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dvolume.cpp, line 1305, as _ZN22QCustom3DVolumePrivate20multipliedAlphaValueEi
inline int QCustom3DVolumePrivate::multipliedAlphaValue(int alpha)
{
    int modifiedAlpha = alpha;
    if (!m_preserveOpacity || alpha != 255) {
        modifiedAlpha = int(m_alphaMultiplier * float(alpha));
        modifiedAlpha = qMin(modifiedAlpha, 255);
    }
    return modifiedAlpha;
}
//  -----------------------------------------------------------------------

//  A QCustom3DVolumePrivate that Python can take functions over in. Every QCustom3DVolumePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCustom3DVolumePrivateCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCustom3DVolumePrivateCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DVolumePrivateCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DVolumePrivateCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DVolumePrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DVolumePrivateCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCustom3DVolumePrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCustom3DVolumePrivate : public QCustom3DVolumePrivate {
public:
  using QCustom3DVolumePrivate::QCustom3DVolumePrivate;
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
      CuteQCustom3DVolumePrivateCall0 call = reinterpret_cast<CuteQCustom3DVolumePrivateCall0>(taken[0]);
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
      CuteQCustom3DVolumePrivateCall1 call = reinterpret_cast<CuteQCustom3DVolumePrivateCall1>(taken[1]);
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
      CuteQCustom3DVolumePrivateCall2 call = reinterpret_cast<CuteQCustom3DVolumePrivateCall2>(taken[2]);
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
      CuteQCustom3DVolumePrivateCall3 call = reinterpret_cast<CuteQCustom3DVolumePrivateCall3>(taken[3]);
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
      CuteQCustom3DVolumePrivateCall4 call = reinterpret_cast<CuteQCustom3DVolumePrivateCall4>(taken[4]);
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
      CuteQCustom3DVolumePrivateCall5 call = reinterpret_cast<CuteQCustom3DVolumePrivateCall5>(taken[5]);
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
      CuteQCustom3DVolumePrivateCall6 call = reinterpret_cast<CuteQCustom3DVolumePrivateCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QCustom3DVolumePrivate::metaObject();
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
    return QCustom3DVolumePrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCustom3DVolumePrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QCustom3DVolumePrivate10metaObjectEv(
    const QCustom3DVolumePrivate *self) {
  return self->metaObject();
}

//  void *QCustom3DVolumePrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QCustom3DVolumePrivate11qt_metacastEPKc(
    QCustom3DVolumePrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCustom3DVolumePrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QCustom3DVolumePrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QCustom3DVolumePrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCustom3DVolumePrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QCustom3DVolumePrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCustom3DVolumePrivate::tr(s, c, n));
}

//  QCustom3DVolumePrivate::QCustom3DVolumePrivate(QCustom3DVolume *q)
extern "C" Q_DECL_EXPORT
QCustom3DVolumePrivate *ritual_ZN22QCustom3DVolumePrivateC1EP15QCustom3DVolume(
    QCustom3DVolume *q) {
  return new CuteQCustom3DVolumePrivate(q);
}

//  QCustom3DVolumePrivate::QCustom3DVolumePrivate(QCustom3DVolume *q, const
//      QVector3D &position, const QVector3D &scaling, const QQuaternion
//      &rotation, int textureWidth, int textureHeight, int textureDepth,
//      QList<uchar> *textureData, QImage::Format textureFormat, const
//      QList<QRgb> &colorTable)
extern "C" Q_DECL_EXPORT
QCustom3DVolumePrivate *ritual_ZN22QCustom3DVolumePrivateC1EP15QCustom3DVolumeRK9QVector3DS4_RK11QQuaternioniiiP5QListIhEN6QImage6FormatERKS8_IjE(
    QCustom3DVolume *q,
    const QVector3D *position,
    const QVector3D *scaling,
    const QQuaternion *rotation,
    int textureWidth,
    int textureHeight,
    int textureDepth,
    QList<uchar> *textureData,
    QImage::Format textureFormat,
    const QList<QRgb> *colorTable) {
  return new CuteQCustom3DVolumePrivate(
      q,
      *position,
      *scaling,
      *rotation,
      textureWidth,
      textureHeight,
      textureDepth,
      textureData,
      textureFormat,
      *colorTable);
}

//  QCustom3DVolumePrivate::~QCustom3DVolumePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCustom3DVolumePrivateD1Ev(QCustom3DVolumePrivate *self) {
  delete self;
}

//  void QCustom3DVolumePrivate::resetDirtyBits()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCustom3DVolumePrivate14resetDirtyBitsEv(
    QCustom3DVolumePrivate *self) {
  self->resetDirtyBits();
}

//  QImage QCustom3DVolumePrivate::renderSlice(Qt::Axis axis, int index)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN22QCustom3DVolumePrivate11renderSliceEN2Qt4AxisEi(
    QCustom3DVolumePrivate *self,
    Qt::Axis axis,
    int index) {
  return new QImage(self->renderSlice(axis, index));
}

//  QCustom3DVolume *QCustom3DVolumePrivate::qptr()
extern "C" Q_DECL_EXPORT
QCustom3DVolume *ritual_ZN22QCustom3DVolumePrivate4qptrEv(
    QCustom3DVolumePrivate *self) {
  return self->qptr();
}

//  int QCustom3DVolumePrivate::multipliedAlphaValue(int alpha)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QCustom3DVolumePrivate20multipliedAlphaValueEi(
    QCustom3DVolumePrivate *self,
    int alpha) {
  return self->multipliedAlphaValue(alpha);
}

//  a Python function taken by a CuteQCustom3DVolumePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCustom3DVolumePrivate(
    QCustom3DVolumePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCustom3DVolumePrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QCustom3DVolumePrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCustom3DVolumePrivate() {
  return &QCustom3DVolumePrivate::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>

//  reads the data member int QCustom3DVolumePrivate::m_textureWidth
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate14m_textureWidth(
    QCustom3DVolumePrivate *self) {
  return self->m_textureWidth;
}

//  writes the data member int QCustom3DVolumePrivate::m_textureWidth
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate14m_textureWidth(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_textureWidth = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_textureHeight
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate15m_textureHeight(
    QCustom3DVolumePrivate *self) {
  return self->m_textureHeight;
}

//  writes the data member int QCustom3DVolumePrivate::m_textureHeight
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate15m_textureHeight(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_textureHeight = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_textureDepth
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate14m_textureDepth(
    QCustom3DVolumePrivate *self) {
  return self->m_textureDepth;
}

//  writes the data member int QCustom3DVolumePrivate::m_textureDepth
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate14m_textureDepth(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_textureDepth = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_sliceIndexX
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate13m_sliceIndexX(
    QCustom3DVolumePrivate *self) {
  return self->m_sliceIndexX;
}

//  writes the data member int QCustom3DVolumePrivate::m_sliceIndexX
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate13m_sliceIndexX(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_sliceIndexX = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_sliceIndexY
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate13m_sliceIndexY(
    QCustom3DVolumePrivate *self) {
  return self->m_sliceIndexY;
}

//  writes the data member int QCustom3DVolumePrivate::m_sliceIndexY
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate13m_sliceIndexY(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_sliceIndexY = value;
}

//  reads the data member int QCustom3DVolumePrivate::m_sliceIndexZ
extern "C" Q_DECL_EXPORT
int ritual_get_22QCustom3DVolumePrivate13m_sliceIndexZ(
    QCustom3DVolumePrivate *self) {
  return self->m_sliceIndexZ;
}

//  writes the data member int QCustom3DVolumePrivate::m_sliceIndexZ
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate13m_sliceIndexZ(
    QCustom3DVolumePrivate *self,
    int value) {
  self->m_sliceIndexZ = value;
}

//  reads the data member QImage::Format
//      QCustom3DVolumePrivate::m_textureFormat
extern "C" Q_DECL_EXPORT
QImage::Format ritual_get_22QCustom3DVolumePrivate15m_textureFormat(
    QCustom3DVolumePrivate *self) {
  return self->m_textureFormat;
}

//  writes the data member QImage::Format
//      QCustom3DVolumePrivate::m_textureFormat
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate15m_textureFormat(
    QCustom3DVolumePrivate *self,
    QImage::Format value) {
  self->m_textureFormat = value;
}

//  reads the data member QList<QRgb> QCustom3DVolumePrivate::m_colorTable
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_22QCustom3DVolumePrivate12m_colorTable(
    QCustom3DVolumePrivate *self) {
  return &self->m_colorTable;
}

//  writes the data member QList<QRgb> QCustom3DVolumePrivate::m_colorTable
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate12m_colorTable(
    QCustom3DVolumePrivate *self,
    const QList<unsigned int> *value) {
  self->m_colorTable = *value;
}

//  reads the data member QList<uchar> *
//      QCustom3DVolumePrivate::m_textureData
extern "C" Q_DECL_EXPORT
QList<uchar> *ritual_get_22QCustom3DVolumePrivate13m_textureData(
    QCustom3DVolumePrivate *self) {
  return self->m_textureData;
}

//  writes the data member QList<uchar> *
//      QCustom3DVolumePrivate::m_textureData
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate13m_textureData(
    QCustom3DVolumePrivate *self,
    QList<uchar> *value) {
  self->m_textureData = value;
}

//  reads the data member float QCustom3DVolumePrivate::m_alphaMultiplier
extern "C" Q_DECL_EXPORT
float ritual_get_22QCustom3DVolumePrivate17m_alphaMultiplier(
    QCustom3DVolumePrivate *self) {
  return self->m_alphaMultiplier;
}

//  writes the data member float QCustom3DVolumePrivate::m_alphaMultiplier
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_alphaMultiplier(
    QCustom3DVolumePrivate *self,
    float value) {
  self->m_alphaMultiplier = value;
}

//  reads the data member bool QCustom3DVolumePrivate::m_preserveOpacity
extern "C" Q_DECL_EXPORT
bool ritual_get_22QCustom3DVolumePrivate17m_preserveOpacity(
    QCustom3DVolumePrivate *self) {
  return self->m_preserveOpacity;
}

//  writes the data member bool QCustom3DVolumePrivate::m_preserveOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_preserveOpacity(
    QCustom3DVolumePrivate *self,
    bool value) {
  self->m_preserveOpacity = value;
}

//  reads the data member bool QCustom3DVolumePrivate::m_useHighDefShader
extern "C" Q_DECL_EXPORT
bool ritual_get_22QCustom3DVolumePrivate18m_useHighDefShader(
    QCustom3DVolumePrivate *self) {
  return self->m_useHighDefShader;
}

//  writes the data member bool QCustom3DVolumePrivate::m_useHighDefShader
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate18m_useHighDefShader(
    QCustom3DVolumePrivate *self,
    bool value) {
  self->m_useHighDefShader = value;
}

//  reads the data member bool QCustom3DVolumePrivate::m_drawSlices
extern "C" Q_DECL_EXPORT
bool ritual_get_22QCustom3DVolumePrivate12m_drawSlices(
    QCustom3DVolumePrivate *self) {
  return self->m_drawSlices;
}

//  writes the data member bool QCustom3DVolumePrivate::m_drawSlices
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate12m_drawSlices(
    QCustom3DVolumePrivate *self,
    bool value) {
  self->m_drawSlices = value;
}

//  reads the data member bool QCustom3DVolumePrivate::m_drawSliceFrames
extern "C" Q_DECL_EXPORT
bool ritual_get_22QCustom3DVolumePrivate17m_drawSliceFrames(
    QCustom3DVolumePrivate *self) {
  return self->m_drawSliceFrames;
}

//  writes the data member bool QCustom3DVolumePrivate::m_drawSliceFrames
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_drawSliceFrames(
    QCustom3DVolumePrivate *self,
    bool value) {
  self->m_drawSliceFrames = value;
}

//  reads the data member QColor QCustom3DVolumePrivate::m_sliceFrameColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_22QCustom3DVolumePrivate17m_sliceFrameColor(
    QCustom3DVolumePrivate *self) {
  return &self->m_sliceFrameColor;
}

//  writes the data member QColor QCustom3DVolumePrivate::m_sliceFrameColor
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_sliceFrameColor(
    QCustom3DVolumePrivate *self,
    const QColor *value) {
  self->m_sliceFrameColor = *value;
}

//  reads the data member QVector3D
//      QCustom3DVolumePrivate::m_sliceFrameWidths
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QCustom3DVolumePrivate18m_sliceFrameWidths(
    QCustom3DVolumePrivate *self) {
  return &self->m_sliceFrameWidths;
}

//  writes the data member QVector3D
//      QCustom3DVolumePrivate::m_sliceFrameWidths
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate18m_sliceFrameWidths(
    QCustom3DVolumePrivate *self,
    const QVector3D *value) {
  self->m_sliceFrameWidths = *value;
}

//  reads the data member QVector3D QCustom3DVolumePrivate::m_sliceFrameGaps
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QCustom3DVolumePrivate16m_sliceFrameGaps(
    QCustom3DVolumePrivate *self) {
  return &self->m_sliceFrameGaps;
}

//  writes the data member QVector3D QCustom3DVolumePrivate::m_sliceFrameGaps
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate16m_sliceFrameGaps(
    QCustom3DVolumePrivate *self,
    const QVector3D *value) {
  self->m_sliceFrameGaps = *value;
}

//  reads the data member QVector3D
//      QCustom3DVolumePrivate::m_sliceFrameThicknesses
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_22QCustom3DVolumePrivate23m_sliceFrameThicknesses(
    QCustom3DVolumePrivate *self) {
  return &self->m_sliceFrameThicknesses;
}

//  writes the data member QVector3D
//      QCustom3DVolumePrivate::m_sliceFrameThicknesses
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate23m_sliceFrameThicknesses(
    QCustom3DVolumePrivate *self,
    const QVector3D *value) {
  self->m_sliceFrameThicknesses = *value;
}

//  reads the data member QCustomVolumeDirtyBitField
//      QCustom3DVolumePrivate::m_dirtyBitsVolume
extern "C" Q_DECL_EXPORT
QCustomVolumeDirtyBitField *ritual_get_22QCustom3DVolumePrivate17m_dirtyBitsVolume(
    QCustom3DVolumePrivate *self) {
  return &self->m_dirtyBitsVolume;
}

//  writes the data member QCustomVolumeDirtyBitField
//      QCustom3DVolumePrivate::m_dirtyBitsVolume
extern "C" Q_DECL_EXPORT
void ritual_set_22QCustom3DVolumePrivate17m_dirtyBitsVolume(
    QCustom3DVolumePrivate *self,
    const QCustomVolumeDirtyBitField *value) {
  self->m_dirtyBitsVolume = *value;
}
