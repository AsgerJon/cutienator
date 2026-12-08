//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/glxyseriesdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/private/glxyseriesdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  GLXYSeriesData &GLXYSeriesData::operator=(const GLXYSeriesData &data)
extern "C" Q_DECL_EXPORT
GLXYSeriesData *ritual_ZN14GLXYSeriesDataaSERKS_(
    GLXYSeriesData *self,
    const GLXYSeriesData *data) {
  return &(self->operator=(*data));
}

//  GLXYSeriesData::~GLXYSeriesData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14GLXYSeriesDataD1Ev(GLXYSeriesData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qlist.h>

//  GLXYSeriesData::GLXYSeriesData()
extern "C" Q_DECL_EXPORT
GLXYSeriesData *ritual_ZN14GLXYSeriesDataC1Ev() {
  return new GLXYSeriesData();
}

//  GLXYSeriesData::GLXYSeriesData(const GLXYSeriesData &other)
extern "C" Q_DECL_EXPORT
GLXYSeriesData *ritual_ZN14GLXYSeriesDataC1ERKS_(
    const GLXYSeriesData *other) {
  return new GLXYSeriesData(*other);
}

//  reads the data member QList<float> GLXYSeriesData::array
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_14GLXYSeriesData5array(GLXYSeriesData *self) {
  return &self->array;
}

//  writes the data member QList<float> GLXYSeriesData::array
extern "C" Q_DECL_EXPORT
void ritual_set_14GLXYSeriesData5array(
    GLXYSeriesData *self,
    const QList<float> *value) {
  self->array = *value;
}

//  reads the data member bool GLXYSeriesData::dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_14GLXYSeriesData5dirty(GLXYSeriesData *self) {
  return self->dirty;
}

//  writes the data member bool GLXYSeriesData::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_14GLXYSeriesData5dirty(GLXYSeriesData *self, bool value) {
  self->dirty = value;
}

//  reads the data member QVector3D GLXYSeriesData::color
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_14GLXYSeriesData5color(GLXYSeriesData *self) {
  return &self->color;
}

//  writes the data member QVector3D GLXYSeriesData::color
extern "C" Q_DECL_EXPORT
void ritual_set_14GLXYSeriesData5color(
    GLXYSeriesData *self,
    const QVector3D *value) {
  self->color = *value;
}

//  reads the data member float GLXYSeriesData::width
extern "C" Q_DECL_EXPORT
float ritual_get_14GLXYSeriesData5width(GLXYSeriesData *self) {
  return self->width;
}

//  writes the data member float GLXYSeriesData::width
extern "C" Q_DECL_EXPORT
void ritual_set_14GLXYSeriesData5width(GLXYSeriesData *self, float value) {
  self->width = value;
}

//  reads the data member QAbstractSeries::SeriesType GLXYSeriesData::type
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_get_14GLXYSeriesData4type(
    GLXYSeriesData *self) {
  return self->type;
}

//  writes the data member QAbstractSeries::SeriesType GLXYSeriesData::type
extern "C" Q_DECL_EXPORT
void ritual_set_14GLXYSeriesData4type(
    GLXYSeriesData *self,
    QAbstractSeries::SeriesType value) {
  self->type = value;
}

//  reads the data member QVector2D GLXYSeriesData::min
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_14GLXYSeriesData3min(GLXYSeriesData *self) {
  return &self->min;
}

//  writes the data member QVector2D GLXYSeriesData::min
extern "C" Q_DECL_EXPORT
void ritual_set_14GLXYSeriesData3min(
    GLXYSeriesData *self,
    const QVector2D *value) {
  self->min = *value;
}

//  reads the data member QVector2D GLXYSeriesData::delta
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_14GLXYSeriesData5delta(GLXYSeriesData *self) {
  return &self->delta;
}

//  writes the data member QVector2D GLXYSeriesData::delta
extern "C" Q_DECL_EXPORT
void ritual_set_14GLXYSeriesData5delta(
    GLXYSeriesData *self,
    const QVector2D *value) {
  self->delta = *value;
}

//  reads the data member bool GLXYSeriesData::visible
extern "C" Q_DECL_EXPORT
bool ritual_get_14GLXYSeriesData7visible(GLXYSeriesData *self) {
  return self->visible;
}

//  writes the data member bool GLXYSeriesData::visible
extern "C" Q_DECL_EXPORT
void ritual_set_14GLXYSeriesData7visible(GLXYSeriesData *self, bool value) {
  self->visible = value;
}

//  reads the data member QMatrix4x4 GLXYSeriesData::matrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_14GLXYSeriesData6matrix(GLXYSeriesData *self) {
  return &self->matrix;
}

//  writes the data member QMatrix4x4 GLXYSeriesData::matrix
extern "C" Q_DECL_EXPORT
void ritual_set_14GLXYSeriesData6matrix(
    GLXYSeriesData *self,
    const QMatrix4x4 *value) {
  self->matrix = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of GLXYSeriesData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_GLXYSeriesData() {
  return new QMetaType(QMetaType::fromType<GLXYSeriesData>());
}
