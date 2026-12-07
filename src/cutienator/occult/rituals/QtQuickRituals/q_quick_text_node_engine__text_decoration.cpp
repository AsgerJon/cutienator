//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextnodeengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextnodeengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qcolor.h>

//  QQuickTextNodeEngine::TextDecoration::TextDecoration()
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine::TextDecoration *ritual_ZN20QQuickTextNodeEngine14TextDecorationC1Ev() {
  return new QQuickTextNodeEngine::TextDecoration();
}

//  QQuickTextNodeEngine::TextDecoration::TextDecoration(const SelectionState
//      &s, const QRectF &r, const QColor &c, QTextCharFormat::UnderlineStyle
//      us)
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine::TextDecoration *ritual_ZN20QQuickTextNodeEngine14TextDecorationC1ERKNS_14SelectionStateERK6QRectFRK6QColorN15QTextCharFormat14UnderlineStyleE(
    const QQuickTextNodeEngine::SelectionState *s,
    const QRectF *r,
    const QColor *c,
    QTextCharFormat::UnderlineStyle us) {
  return new QQuickTextNodeEngine::TextDecoration(*s, *r, *c, us);
}

//  reads the data member SelectionState
//      QQuickTextNodeEngine::TextDecoration::selectionState
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine::SelectionState ritual_get_20QQuickTextNodeEngine14TextDecoration14selectionState(
    QQuickTextNodeEngine::TextDecoration *self) {
  return self->selectionState;
}

//  writes the data member SelectionState
//      QQuickTextNodeEngine::TextDecoration::selectionState
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine14TextDecoration14selectionState(
    QQuickTextNodeEngine::TextDecoration *self,
    QQuickTextNodeEngine::SelectionState value) {
  self->selectionState = value;
}

//  reads the data member QTextCharFormat::UnderlineStyle
//      QQuickTextNodeEngine::TextDecoration::underlineStyle
extern "C" Q_DECL_EXPORT
QTextCharFormat::UnderlineStyle ritual_get_20QQuickTextNodeEngine14TextDecoration14underlineStyle(
    QQuickTextNodeEngine::TextDecoration *self) {
  return self->underlineStyle;
}

//  writes the data member QTextCharFormat::UnderlineStyle
//      QQuickTextNodeEngine::TextDecoration::underlineStyle
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine14TextDecoration14underlineStyle(
    QQuickTextNodeEngine::TextDecoration *self,
    QTextCharFormat::UnderlineStyle value) {
  self->underlineStyle = value;
}

//  reads the data member QRectF QQuickTextNodeEngine::TextDecoration::rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_20QQuickTextNodeEngine14TextDecoration4rect(
    QQuickTextNodeEngine::TextDecoration *self) {
  return &self->rect;
}

//  writes the data member QRectF QQuickTextNodeEngine::TextDecoration::rect
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine14TextDecoration4rect(
    QQuickTextNodeEngine::TextDecoration *self,
    const QRectF *value) {
  self->rect = *value;
}

//  reads the data member QColor QQuickTextNodeEngine::TextDecoration::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QQuickTextNodeEngine14TextDecoration5color(
    QQuickTextNodeEngine::TextDecoration *self) {
  return &self->color;
}

//  writes the data member QColor QQuickTextNodeEngine::TextDecoration::color
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine14TextDecoration5color(
    QQuickTextNodeEngine::TextDecoration *self,
    const QColor *value) {
  self->color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQuickTextNodeEngine::TextDecoration>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickTextNodeEngine::TextDecoration> *ritual_list_make_QQuickTextNodeEngine__TextDecoration() {
  return new QList<QQuickTextNodeEngine::TextDecoration>();
}

//  void QList<QQuickTextNodeEngine::TextDecoration>::append(const
//      QQuickTextNodeEngine::TextDecoration &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickTextNodeEngine__TextDecoration(
    QList<QQuickTextNodeEngine::TextDecoration> *self,
    const QQuickTextNodeEngine::TextDecoration *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickTextNodeEngine::TextDecoration>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickTextNodeEngine__TextDecoration(
    const QList<QQuickTextNodeEngine::TextDecoration> *self) {
  return self->size();
}

//  const QQuickTextNodeEngine::TextDecoration
//      &QList<QQuickTextNodeEngine::TextDecoration>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine::TextDecoration *ritual_list_at_QQuickTextNodeEngine__TextDecoration(
    const QList<QQuickTextNodeEngine::TextDecoration> *self,
    long long index) {
  return new QQuickTextNodeEngine::TextDecoration(self->at(index));
}

//  QList<QQuickTextNodeEngine::TextDecoration>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickTextNodeEngine__TextDecoration(
    QList<QQuickTextNodeEngine::TextDecoration> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickTextNodeEngine::TextDecoration::~TextDecoration()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine14TextDecorationD1Ev(
    QQuickTextNodeEngine::TextDecoration *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextNodeEngine::TextDecoration, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextNodeEngine_TextDecoration() {
  return new QMetaType(QMetaType::fromType<QQuickTextNodeEngine::TextDecoration>());
}

//  the QMetaType of QList<QQuickTextNodeEngine::TextDecoration>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickTextNodeEngine__TextDecoration() {
  return new QMetaType(QMetaType::fromType<QList<QQuickTextNodeEngine::TextDecoration>>());
}

//  the QMetaSequence of QList<QQuickTextNodeEngine::TextDecoration>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickTextNodeEngine__TextDecoration() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickTextNodeEngine::TextDecoration>>());
}
