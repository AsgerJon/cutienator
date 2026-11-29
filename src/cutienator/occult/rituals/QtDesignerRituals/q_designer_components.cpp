//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/qdesigner_components.h, Qt 6.12.0. Changes made here are lost.
#include <QtDesigner/QtDesigner>
#include <QtDesigner/qdesigner_components.h>

//  QDesignerComponents::~QDesignerComponents()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDesignerComponentsD1Ev(QDesignerComponents *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDesignerComponents::QDesignerComponents()
extern "C" Q_DECL_EXPORT
QDesignerComponents *ritual_ZN19QDesignerComponentsC1Ev() {
  return new QDesignerComponents();
}

//  QDesignerComponents::QDesignerComponents(const QDesignerComponents
//      &other)
extern "C" Q_DECL_EXPORT
QDesignerComponents *ritual_ZN19QDesignerComponentsC1ERKS_(
    const QDesignerComponents *other) {
  return new QDesignerComponents(*other);
}
