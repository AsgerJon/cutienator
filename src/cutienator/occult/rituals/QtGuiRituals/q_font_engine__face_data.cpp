//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFontEngine::FaceData::~FaceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine8FaceDataD1Ev(QFontEngine::FaceData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFontEngine::FaceData::FaceData()
extern "C" Q_DECL_EXPORT
QFontEngine::FaceData *ritual_ZN11QFontEngine8FaceDataC1Ev() {
  return new QFontEngine::FaceData();
}

//  QFontEngine::FaceData::FaceData(const QFontEngine::FaceData &other)
extern "C" Q_DECL_EXPORT
QFontEngine::FaceData *ritual_ZN11QFontEngine8FaceDataC1ERKS0_(
    const QFontEngine::FaceData *other) {
  return new QFontEngine::FaceData(*other);
}

//  reads the data member void * QFontEngine::FaceData::user_data
extern "C" Q_DECL_EXPORT
void *ritual_get_11QFontEngine8FaceData9user_data(
    QFontEngine::FaceData *self) {
  return self->user_data;
}

//  writes the data member void * QFontEngine::FaceData::user_data
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine8FaceData9user_data(
    QFontEngine::FaceData *self,
    void *value) {
  self->user_data = value;
}

//  reads the data member qt_get_font_table_func_t
//      QFontEngine::FaceData::get_font_table
extern "C" Q_DECL_EXPORT
void *ritual_get_11QFontEngine8FaceData14get_font_table(
    QFontEngine::FaceData *self) {
  return reinterpret_cast<void *>(self->get_font_table);
}

//  writes the data member qt_get_font_table_func_t
//      QFontEngine::FaceData::get_font_table
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine8FaceData14get_font_table(
    QFontEngine::FaceData *self,
    void *value) {
  self->get_font_table = reinterpret_cast<qt_get_font_table_func_t>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontEngine::FaceData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngine_FaceData() {
  return new QMetaType(QMetaType::fromType<QFontEngine::FaceData>());
}
