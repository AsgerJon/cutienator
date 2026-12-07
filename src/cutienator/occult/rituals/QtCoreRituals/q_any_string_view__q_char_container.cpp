//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qanystringview.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qanystringview.h>
#include <QtCore/qchar.h>

//  QAnyStringView::QCharContainer::QCharContainer()
extern "C" Q_DECL_EXPORT
QAnyStringView::QCharContainer *ritual_ZN14QAnyStringView14QCharContainerC1Ev() {
  return new QAnyStringView::QCharContainer();
}

//  reads the data member QChar QAnyStringView::QCharContainer::ch
extern "C" Q_DECL_EXPORT
QChar *ritual_get_14QAnyStringView14QCharContainer2ch(
    QAnyStringView::QCharContainer *self) {
  return &self->ch;
}

//  writes the data member QChar QAnyStringView::QCharContainer::ch
extern "C" Q_DECL_EXPORT
void ritual_set_14QAnyStringView14QCharContainer2ch(
    QAnyStringView::QCharContainer *self,
    const QChar *value) {
  self->ch = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QAnyStringView::QCharContainer::~QCharContainer()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QAnyStringView14QCharContainerD1Ev(
    QAnyStringView::QCharContainer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAnyStringView::QCharContainer, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAnyStringView_QCharContainer() {
  return new QMetaType(QMetaType::fromType<QAnyStringView::QCharContainer>());
}
