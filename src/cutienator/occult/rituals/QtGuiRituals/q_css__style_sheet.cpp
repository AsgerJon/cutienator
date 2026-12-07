//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcssparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCss::StyleSheet::StyleSheet()
extern "C" Q_DECL_EXPORT
QCss::StyleSheet *ritual_ZN4QCss10StyleSheetC1Ev() {
  return new QCss::StyleSheet();
}

//  void QCss::StyleSheet::buildIndexes(Qt::CaseSensitivity
//      nameCaseSensitivity)
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss10StyleSheet12buildIndexesEN2Qt15CaseSensitivityE(
    QCss::StyleSheet *self,
    Qt::CaseSensitivity nameCaseSensitivity) {
  self->buildIndexes(nameCaseSensitivity);
}

//  QCss::StyleSheet::~StyleSheet()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss10StyleSheetD1Ev(QCss::StyleSheet *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtCore/qlist.h>

//  QCss::StyleSheet::StyleSheet(const QCss::StyleSheet &other)
extern "C" Q_DECL_EXPORT
QCss::StyleSheet *ritual_ZN4QCss10StyleSheetC1ERKS0_(
    const QCss::StyleSheet *other) {
  return new QCss::StyleSheet(*other);
}

//  reads the data member QList<StyleRule> QCss::StyleSheet::styleRules
extern "C" Q_DECL_EXPORT
QList<QCss::StyleRule> *ritual_get_4QCss10StyleSheet10styleRules(
    QCss::StyleSheet *self) {
  return &self->styleRules;
}

//  writes the data member QList<StyleRule> QCss::StyleSheet::styleRules
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10StyleSheet10styleRules(
    QCss::StyleSheet *self,
    const QList<QCss::StyleRule> *value) {
  self->styleRules = *value;
}

//  reads the data member QList<MediaRule> QCss::StyleSheet::mediaRules
extern "C" Q_DECL_EXPORT
QList<QCss::MediaRule> *ritual_get_4QCss10StyleSheet10mediaRules(
    QCss::StyleSheet *self) {
  return &self->mediaRules;
}

//  writes the data member QList<MediaRule> QCss::StyleSheet::mediaRules
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10StyleSheet10mediaRules(
    QCss::StyleSheet *self,
    const QList<QCss::MediaRule> *value) {
  self->mediaRules = *value;
}

//  reads the data member QList<PageRule> QCss::StyleSheet::pageRules
extern "C" Q_DECL_EXPORT
QList<QCss::PageRule> *ritual_get_4QCss10StyleSheet9pageRules(
    QCss::StyleSheet *self) {
  return &self->pageRules;
}

//  writes the data member QList<PageRule> QCss::StyleSheet::pageRules
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10StyleSheet9pageRules(
    QCss::StyleSheet *self,
    const QList<QCss::PageRule> *value) {
  self->pageRules = *value;
}

//  reads the data member QList<AnimationRule>
//      QCss::StyleSheet::animationRules
extern "C" Q_DECL_EXPORT
QList<QCss::AnimationRule> *ritual_get_4QCss10StyleSheet14animationRules(
    QCss::StyleSheet *self) {
  return &self->animationRules;
}

//  writes the data member QList<AnimationRule>
//      QCss::StyleSheet::animationRules
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10StyleSheet14animationRules(
    QCss::StyleSheet *self,
    const QList<QCss::AnimationRule> *value) {
  self->animationRules = *value;
}

//  reads the data member QList<ImportRule> QCss::StyleSheet::importRules
extern "C" Q_DECL_EXPORT
QList<QCss::ImportRule> *ritual_get_4QCss10StyleSheet11importRules(
    QCss::StyleSheet *self) {
  return &self->importRules;
}

//  writes the data member QList<ImportRule> QCss::StyleSheet::importRules
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10StyleSheet11importRules(
    QCss::StyleSheet *self,
    const QList<QCss::ImportRule> *value) {
  self->importRules = *value;
}

//  reads the data member StyleSheetOrigin QCss::StyleSheet::origin
extern "C" Q_DECL_EXPORT
QCss::StyleSheetOrigin ritual_get_4QCss10StyleSheet6origin(
    QCss::StyleSheet *self) {
  return self->origin;
}

//  writes the data member StyleSheetOrigin QCss::StyleSheet::origin
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10StyleSheet6origin(
    QCss::StyleSheet *self,
    QCss::StyleSheetOrigin value) {
  self->origin = value;
}

//  reads the data member int QCss::StyleSheet::depth
extern "C" Q_DECL_EXPORT
int ritual_get_4QCss10StyleSheet5depth(QCss::StyleSheet *self) {
  return self->depth;
}

//  writes the data member int QCss::StyleSheet::depth
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss10StyleSheet5depth(QCss::StyleSheet *self, int value) {
  self->depth = value;
}

//  QList<QCss::StyleSheet>::QList()
extern "C" Q_DECL_EXPORT
QList<QCss::StyleSheet> *ritual_list_make_QCss__StyleSheet() {
  return new QList<QCss::StyleSheet>();
}

//  void QList<QCss::StyleSheet>::append(const QCss::StyleSheet &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCss__StyleSheet(
    QList<QCss::StyleSheet> *self,
    const QCss::StyleSheet *element) {
  self->append(*element);
}

//  qsizetype QList<QCss::StyleSheet>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCss__StyleSheet(
    const QList<QCss::StyleSheet> *self) {
  return self->size();
}

//  const QCss::StyleSheet &QList<QCss::StyleSheet>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCss::StyleSheet *ritual_list_at_QCss__StyleSheet(
    const QList<QCss::StyleSheet> *self,
    long long index) {
  return new QCss::StyleSheet(self->at(index));
}

//  QList<QCss::StyleSheet>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCss__StyleSheet(QList<QCss::StyleSheet> *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::StyleSheet, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_StyleSheet() {
  return new QMetaType(QMetaType::fromType<QCss::StyleSheet>());
}

//  the QMetaType of QList<QCss::StyleSheet>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCss__StyleSheet() {
  return new QMetaType(QMetaType::fromType<QList<QCss::StyleSheet>>());
}

//  the QMetaSequence of QList<QCss::StyleSheet>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCss__StyleSheet() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCss::StyleSheet>>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
