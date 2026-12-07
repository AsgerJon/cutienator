//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvascustombrush_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcanvascustombrush_p.h>
#include <QtCanvasPainter/private/qcpaint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvascustombrush.h>
#include <QtCanvasPainter/qcanvasbrush.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvascustombrush.h>
#include <QtCanvasPainter/private/qcanvascustombrush_p.h>
#include <QtCore/QFile>
#include <QtCore/QDebug>
#include <QtCore/QDataStream>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/qcanvascustombrush.cpp, line 538, as _ZN25QCanvasCustomBrushPrivate5cloneEv
inline QCanvasBrushPrivate *QCanvasCustomBrushPrivate::clone()
{
    return new QCanvasCustomBrushPrivate(*this);
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvascustombrush.cpp, line 543, as _ZNK25QCanvasCustomBrushPrivate11createPaintEP14QCanvasPainter
inline QCPaint QCanvasCustomBrushPrivate::createPaint(QCanvasPainter *) const
{
    QCPaint empty;
    return empty;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvascustombrush.cpp, line 328, as _ZNK25QCanvasCustomBrushPrivate6equalsERK19QCanvasBrushPrivate
inline bool QCanvasCustomBrushPrivate::equals(const QCanvasBrushPrivate &other) const noexcept
{
    Q_ASSERT(other.type == type);
    const auto &bd = static_cast<const QCanvasCustomBrushPrivate &>(other);

    if (fragmentShader != bd.fragmentShader
        || vertexShader != bd.vertexShader
        || timeRunning != bd.timeRunning
        || time != bd.time
        || data[0] != bd.data[0]
        || data[1] != bd.data[1]
        || data[2] != bd.data[2]
        || data[3] != bd.data[3])
        return false;

    return true;
}
//  -----------------------------------------------------------------------

//  A QCanvasCustomBrushPrivate that Python can take functions over in. Every QCanvasCustomBrushPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQCanvasCustomBrushPrivateCall0)(const void *, int *);
typedef bool (*CuteQCanvasCustomBrushPrivateCall1)(const void *, const QCanvasBrushPrivate *, int *);
typedef const QCPaint * (*CuteQCanvasCustomBrushPrivateCall2)(const void *, QCanvasPainter *, int *);
class CuteQCanvasCustomBrushPrivate : public QCanvasCustomBrushPrivate {
public:
  using QCanvasCustomBrushPrivate::QCanvasCustomBrushPrivate;
  CuteQCanvasCustomBrushPrivate(const QCanvasCustomBrushPrivate & other) : QCanvasCustomBrushPrivate(other) {}
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QCanvasBrushPrivate5cloneEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QCanvasBrushPrivate6equalsERKS_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QCanvasBrushPrivate11createPaintEP14QCanvasPainter")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  QCanvasBrushPrivate *QCanvasCustomBrushPrivate::clone()
  QCanvasBrushPrivate *clone() override {
    if (taken[0]) {
      int handled = 0;
      CuteQCanvasCustomBrushPrivateCall0 call = reinterpret_cast<CuteQCanvasCustomBrushPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QCanvasBrushPrivate *>(given);
    }
    return QCanvasCustomBrushPrivate::clone();
  }

  //  bool QCanvasCustomBrushPrivate::equals(const QCanvasBrushPrivate
  //      &other) const
  bool equals(const QCanvasBrushPrivate &other) const noexcept override {
    if (taken[1]) {
      int handled = 0;
      CuteQCanvasCustomBrushPrivateCall1 call = reinterpret_cast<CuteQCanvasCustomBrushPrivateCall1>(taken[1]);
      bool given = call(this, &other, &handled);
      if (handled) return given;
    }
    return QCanvasCustomBrushPrivate::equals(other);
  }

  //  QCPaint QCanvasCustomBrushPrivate::createPaint(QCanvasPainter
  //      *painter) const
  QCPaint createPaint(QCanvasPainter *painter) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQCanvasCustomBrushPrivateCall2 call = reinterpret_cast<CuteQCanvasCustomBrushPrivateCall2>(taken[2]);
      const QCPaint * given = call(this, painter, &handled);
      if (handled && given) return *given;
    }
    return QCanvasCustomBrushPrivate::createPaint(painter);
  }
};

//  QCanvasCustomBrushPrivate::QCanvasCustomBrushPrivate()
extern "C" Q_DECL_EXPORT
QCanvasCustomBrushPrivate *ritual_ZN25QCanvasCustomBrushPrivateC1Ev() {
  return new CuteQCanvasCustomBrushPrivate();
}

//  QCanvasCustomBrushPrivate::QCanvasCustomBrushPrivate(const
//      QCanvasCustomBrushPrivate &a0)
extern "C" Q_DECL_EXPORT
QCanvasCustomBrushPrivate *ritual_ZN25QCanvasCustomBrushPrivateC1ERKS_(
    const QCanvasCustomBrushPrivate *a0) {
  return new CuteQCanvasCustomBrushPrivate(*a0);
}

//  QCanvasBrushPrivate *QCanvasCustomBrushPrivate::clone()
extern "C" Q_DECL_EXPORT
QCanvasBrushPrivate *ritual_ZN25QCanvasCustomBrushPrivate5cloneEv(
    QCanvasCustomBrushPrivate *self) {
  return self->clone();
}

//  bool QCanvasCustomBrushPrivate::equals(const QCanvasBrushPrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QCanvasCustomBrushPrivate6equalsERK19QCanvasBrushPrivate(
    const QCanvasCustomBrushPrivate *self,
    const QCanvasBrushPrivate *other) {
  return self->equals(*other);
}

//  QCPaint QCanvasCustomBrushPrivate::createPaint(QCanvasPainter *painter)
//      const
extern "C" Q_DECL_EXPORT
QCPaint *ritual_ZNK25QCanvasCustomBrushPrivate11createPaintEP14QCanvasPainter(
    const QCanvasCustomBrushPrivate *self,
    QCanvasPainter *painter) {
  return new QCPaint(self->createPaint(painter));
}

//  QCanvasCustomBrushPrivate
//      *QCanvasCustomBrushPrivate::get(QCanvasCustomBrush *brush)
extern "C" Q_DECL_EXPORT
QCanvasCustomBrushPrivate *ritual_ZN25QCanvasCustomBrushPrivate3getEP18QCanvasCustomBrush(
    QCanvasCustomBrush *brush) {
  return QCanvasCustomBrushPrivate::get(brush);
}

//  const QCanvasCustomBrushPrivate *QCanvasCustomBrushPrivate::get(const
//      QCanvasCustomBrush *brush)
extern "C" Q_DECL_EXPORT
const QCanvasCustomBrushPrivate *ritual_ZN25QCanvasCustomBrushPrivate3getEPK18QCanvasCustomBrush(
    const QCanvasCustomBrush *brush) {
  return QCanvasCustomBrushPrivate::get(brush);
}

//  QCanvasCustomBrushPrivate
//      *QCanvasCustomBrushPrivate::get(QCanvasCustomBrush &brush)
extern "C" Q_DECL_EXPORT
QCanvasCustomBrushPrivate *ritual_ZN25QCanvasCustomBrushPrivate3getER18QCanvasCustomBrush(
    QCanvasCustomBrush *brush) {
  return QCanvasCustomBrushPrivate::get(*brush);
}

//  const QCanvasCustomBrushPrivate *QCanvasCustomBrushPrivate::get(const
//      QCanvasCustomBrush &brush)
extern "C" Q_DECL_EXPORT
const QCanvasCustomBrushPrivate *ritual_ZN25QCanvasCustomBrushPrivate3getERK18QCanvasCustomBrush(
    const QCanvasCustomBrush *brush) {
  return QCanvasCustomBrushPrivate::get(*brush);
}

//  QCanvasCustomBrush
//      QCanvasCustomBrushPrivate::create(QCanvasCustomBrushPrivate *p)
extern "C" Q_DECL_EXPORT
QCanvasCustomBrush *ritual_ZN25QCanvasCustomBrushPrivate6createEPS_(
    QCanvasCustomBrushPrivate *p) {
  return new QCanvasCustomBrush(QCanvasCustomBrushPrivate::create(p));
}

//  QCanvasCustomBrush QCanvasCustomBrushPrivate::getFromCanvasBrush(const
//      QCanvasBrush &brush)
extern "C" Q_DECL_EXPORT
QCanvasCustomBrush *ritual_ZN25QCanvasCustomBrushPrivate18getFromCanvasBrushERK12QCanvasBrush(
    const QCanvasBrush *brush) {
  return new QCanvasCustomBrush(
      QCanvasCustomBrushPrivate::getFromCanvasBrush(
          *brush));
}

//  QCanvasCustomBrushPrivate::~QCanvasCustomBrushPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCanvasCustomBrushPrivateD1Ev(
    QCanvasCustomBrushPrivate *self) {
  delete self;
}

//  a Python function taken by a CuteQCanvasCustomBrushPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCanvasCustomBrushPrivate(
    QCanvasCustomBrushPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCanvasCustomBrushPrivate *>(self)->take(key, call);
}

//  QCanvasBrushPrivate *QCanvasCustomBrushPrivate::clone()
extern "C" Q_DECL_EXPORT
QCanvasBrushPrivate *ritual_own_ZN25QCanvasCustomBrushPrivate5cloneEv(
    QCanvasCustomBrushPrivate *self) {
  return self->QCanvasCustomBrushPrivate::clone();
}

//  QCPaint QCanvasCustomBrushPrivate::createPaint(QCanvasPainter *painter)
//      const
extern "C" Q_DECL_EXPORT
QCPaint *ritual_own_ZNK25QCanvasCustomBrushPrivate11createPaintEP14QCanvasPainter(
    const QCanvasCustomBrushPrivate *self,
    QCanvasPainter *painter) {
  return new QCPaint(self->QCanvasCustomBrushPrivate::createPaint(painter));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/QtGui>
#include <QtGui/rhi/qshader.h>

//  reads the data member QShader QCanvasCustomBrushPrivate::fragmentShader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_25QCanvasCustomBrushPrivate14fragmentShader(
    QCanvasCustomBrushPrivate *self) {
  return &self->fragmentShader;
}

//  writes the data member QShader QCanvasCustomBrushPrivate::fragmentShader
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasCustomBrushPrivate14fragmentShader(
    QCanvasCustomBrushPrivate *self,
    const QShader *value) {
  self->fragmentShader = *value;
}

//  reads the data member QShader QCanvasCustomBrushPrivate::vertexShader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_25QCanvasCustomBrushPrivate12vertexShader(
    QCanvasCustomBrushPrivate *self) {
  return &self->vertexShader;
}

//  writes the data member QShader QCanvasCustomBrushPrivate::vertexShader
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasCustomBrushPrivate12vertexShader(
    QCanvasCustomBrushPrivate *self,
    const QShader *value) {
  self->vertexShader = *value;
}

//  reads the data member bool QCanvasCustomBrushPrivate::timeRunning
extern "C" Q_DECL_EXPORT
bool ritual_get_25QCanvasCustomBrushPrivate11timeRunning(
    QCanvasCustomBrushPrivate *self) {
  return self->timeRunning;
}

//  writes the data member bool QCanvasCustomBrushPrivate::timeRunning
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasCustomBrushPrivate11timeRunning(
    QCanvasCustomBrushPrivate *self,
    bool value) {
  self->timeRunning = value;
}

//  reads the data member float QCanvasCustomBrushPrivate::time
extern "C" Q_DECL_EXPORT
float ritual_get_25QCanvasCustomBrushPrivate4time(
    QCanvasCustomBrushPrivate *self) {
  return self->time;
}

//  writes the data member float QCanvasCustomBrushPrivate::time
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanvasCustomBrushPrivate4time(
    QCanvasCustomBrushPrivate *self,
    float value) {
  self->time = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QCanvasCustomBrushPrivate::equals(const QCanvasBrushPrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK25QCanvasCustomBrushPrivate6equalsERK19QCanvasBrushPrivate(
    const QCanvasCustomBrushPrivate *self,
    const QCanvasBrushPrivate *other) {
  return self->QCanvasCustomBrushPrivate::equals(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasCustomBrushPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasCustomBrushPrivate() {
  return new QMetaType(QMetaType::fromType<QCanvasCustomBrushPrivate>());
}
