//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformscreen.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformscreen.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPlatformScreen::Mode::~Mode()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformScreen4ModeD1Ev(QPlatformScreen::Mode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  QPlatformScreen::Mode::Mode()
extern "C" Q_DECL_EXPORT
QPlatformScreen::Mode *ritual_ZN15QPlatformScreen4ModeC1Ev() {
  return new QPlatformScreen::Mode();
}

//  QPlatformScreen::Mode::Mode(const QPlatformScreen::Mode &other)
extern "C" Q_DECL_EXPORT
QPlatformScreen::Mode *ritual_ZN15QPlatformScreen4ModeC1ERKS0_(
    const QPlatformScreen::Mode *other) {
  return new QPlatformScreen::Mode(*other);
}

//  reads the data member QSize QPlatformScreen::Mode::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_15QPlatformScreen4Mode4size(QPlatformScreen::Mode *self) {
  return &self->size;
}

//  writes the data member QSize QPlatformScreen::Mode::size
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformScreen4Mode4size(
    QPlatformScreen::Mode *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member qreal QPlatformScreen::Mode::refreshRate
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QPlatformScreen4Mode11refreshRate(
    QPlatformScreen::Mode *self) {
  return self->refreshRate;
}

//  writes the data member qreal QPlatformScreen::Mode::refreshRate
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformScreen4Mode11refreshRate(
    QPlatformScreen::Mode *self,
    qreal value) {
  self->refreshRate = value;
}

//  QList<QPlatformScreen::Mode>::QList()
extern "C" Q_DECL_EXPORT
QList<QPlatformScreen::Mode> *ritual_list_make_QPlatformScreen__Mode() {
  return new QList<QPlatformScreen::Mode>();
}

//  void QList<QPlatformScreen::Mode>::append(const QPlatformScreen::Mode
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPlatformScreen__Mode(
    QList<QPlatformScreen::Mode> *self,
    const QPlatformScreen::Mode *element) {
  self->append(*element);
}

//  qsizetype QList<QPlatformScreen::Mode>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPlatformScreen__Mode(
    const QList<QPlatformScreen::Mode> *self) {
  return self->size();
}

//  const QPlatformScreen::Mode &QList<QPlatformScreen::Mode>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QPlatformScreen::Mode *ritual_list_at_QPlatformScreen__Mode(
    const QList<QPlatformScreen::Mode> *self,
    long long index) {
  return new QPlatformScreen::Mode(self->at(index));
}

//  QList<QPlatformScreen::Mode>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPlatformScreen__Mode(
    QList<QPlatformScreen::Mode> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformScreen::Mode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformScreen_Mode() {
  return new QMetaType(QMetaType::fromType<QPlatformScreen::Mode>());
}

//  the QMetaType of QList<QPlatformScreen::Mode>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPlatformScreen__Mode() {
  return new QMetaType(QMetaType::fromType<QList<QPlatformScreen::Mode>>());
}

//  the QMetaSequence of QList<QPlatformScreen::Mode>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPlatformScreen__Mode() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPlatformScreen::Mode>>());
}
